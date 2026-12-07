from flask import Flask, request, redirect, url_for, session, flash, render_template, Response, abort
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from pathlib import Path
from datetime import datetime
import sqlite3, os, csv, io, re
from contextlib import contextmanager

BASE = Path(__file__).resolve().parent
DB_PATH = BASE / 'data' / 'empleos.db'
DB_PATH.parent.mkdir(exist_ok=True)
app = Flask(__name__)
app.secret_key = os.environ.get('EMPLeOS_SECRET', 'cambia-esta-clave-en-produccion-2026')
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024


@contextmanager
def db():
    # Cada bloque with obtiene una conexión independiente y SIEMPRE la cierra.
    # sqlite3.Connection como context manager solo confirma/revierte; no cierra.
    con = sqlite3.connect(DB_PATH, timeout=15)
    con.row_factory = sqlite3.Row
    con.execute('PRAGMA foreign_keys = ON')
    con.execute('PRAGMA busy_timeout = 30000')
    try:
        yield con
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()


def init_db():
    with db() as c:
        c.executescript('''
        CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL, password TEXT NOT NULL, role TEXT NOT NULL CHECK(role IN ('candidate','recruiter','admin')), active INTEGER DEFAULT 1, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS profiles(id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER UNIQUE REFERENCES users(id) ON DELETE CASCADE, headline TEXT DEFAULT '', location TEXT DEFAULT '', availability TEXT DEFAULT 'Inmediata', modalities TEXT DEFAULT 'Presencial', skills TEXT DEFAULT '', experience TEXT DEFAULT '', education TEXT DEFAULT '');
        CREATE TABLE IF NOT EXISTS companies(id INTEGER PRIMARY KEY AUTOINCREMENT, owner_id INTEGER REFERENCES users(id), name TEXT NOT NULL, sector TEXT DEFAULT '', location TEXT DEFAULT '', description TEXT DEFAULT '', slug TEXT UNIQUE);
        CREATE TABLE IF NOT EXISTS jobs(id INTEGER PRIMARY KEY AUTOINCREMENT, company_id INTEGER REFERENCES companies(id), recruiter_id INTEGER REFERENCES users(id), title TEXT NOT NULL, description TEXT NOT NULL, modality TEXT DEFAULT 'Híbrido', location TEXT DEFAULT '', salary_min INTEGER DEFAULT 0, salary_max INTEGER DEFAULT 0, experience TEXT DEFAULT 'Sin experiencia', sector TEXT DEFAULT '', skills TEXT DEFAULT '', status TEXT DEFAULT 'published', created_at TEXT DEFAULT CURRENT_TIMESTAMP, closes_at TEXT);
        CREATE TABLE IF NOT EXISTS cvs(id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER REFERENCES users(id) ON DELETE CASCADE, title TEXT NOT NULL, summary TEXT DEFAULT '', experience TEXT DEFAULT '', education TEXT DEFAULT '', skills TEXT DEFAULT '', version INTEGER DEFAULT 1, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS applications(id INTEGER PRIMARY KEY AUTOINCREMENT, job_id INTEGER REFERENCES jobs(id), candidate_id INTEGER REFERENCES users(id), cv_id INTEGER REFERENCES cvs(id), cv_snapshot TEXT DEFAULT '', status TEXT DEFAULT 'enviado', created_at TEXT DEFAULT CURRENT_TIMESTAMP, UNIQUE(job_id,candidate_id));
        CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY AUTOINCREMENT, application_id INTEGER REFERENCES applications(id) ON DELETE CASCADE, sender_id INTEGER REFERENCES users(id), body TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS interviews(id INTEGER PRIMARY KEY AUTOINCREMENT, application_id INTEGER REFERENCES applications(id) ON DELETE CASCADE, scheduled_at TEXT NOT NULL, status TEXT DEFAULT 'propuesta');
        CREATE TABLE IF NOT EXISTS alerts(id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER REFERENCES users(id) ON DELETE CASCADE, keyword TEXT DEFAULT '', location TEXT DEFAULT '', modality TEXT DEFAULT '', active INTEGER DEFAULT 1);
        CREATE TABLE IF NOT EXISTS notifications(id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER REFERENCES users(id) ON DELETE CASCADE, body TEXT NOT NULL, is_read INTEGER DEFAULT 0, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY AUTOINCREMENT, actor_id INTEGER, action TEXT, detail TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
        ''')
        if c.execute('SELECT COUNT(*) n FROM users').fetchone()['n'] == 0:
            demo=[('Administración','admin@empleos.demo','Admin123*','admin'),('María Candidata','candidata@empleos.demo','Demo123*','candidate'),('Carlos Reclutador','empresa@empleos.demo','Demo123*','recruiter')]
            for n,e,p,r in demo: c.execute('INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)',(n,e,generate_password_hash(p),r))
            c.execute('INSERT INTO profiles(user_id,headline,location,skills,experience,education) VALUES(2,?,?,?,?,?)',('Auxiliar administrativa','Barranquilla, Atlántico','Excel, Atención al cliente, Organización','Prácticas de apoyo administrativo','Técnico en asistencia administrativa'))
            c.execute('INSERT INTO companies(owner_id,name,sector,location,description,slug) VALUES(3,?,?,?,?,?)',('Talento Caribe','Servicios','Barranquilla, Atlántico','Conectamos talento con oportunidades reales.','talento-caribe'))
            company=c.execute('SELECT id FROM companies LIMIT 1').fetchone()['id']
            jobs=[('Auxiliar administrativo','Apoyo a procesos administrativos, archivo, atención al cliente y manejo básico de Excel.','Presencial','Barranquilla, Atlántico',1500000,1900000,'Junior','Servicios','Excel, organización, servicio al cliente'),('Desarrollador Python Junior','Participar en el desarrollo de aplicaciones, pruebas y mantenimiento de sistemas.','Híbrido','Barranquilla, Atlántico',2200000,3200000,'Junior','Tecnología','Python, SQLite, Git'),('Asesor de servicio al cliente','Atender solicitudes, resolver inquietudes y brindar una experiencia positiva.','Remoto','Colombia',1600000,2100000,'Sin experiencia','Comercio','Comunicación, empatía, atención al cliente')]
            for j in jobs:c.execute('INSERT INTO jobs(company_id,recruiter_id,title,description,modality,location,salary_min,salary_max,experience,sector,skills) VALUES(?,?,?,?,?,?,?,?,?,?,?)',(company,3,*j))
            c.execute('INSERT INTO cvs(user_id,title,summary,experience,education,skills) VALUES(2,?,?,?,?,?)',('CV principal','Perfil orientado al apoyo administrativo y servicio al cliente.','Experiencia formativa en procesos administrativos.','Técnico en asistencia administrativa','Excel, Atención al cliente, Organización'))
            c.execute('INSERT INTO notifications(user_id,body) VALUES(2,?)',('¡Bienvenida a Empleos! Completa tu perfil y explora las vacantes disponibles.',))


def current_user():
    if 'uid' not in session: return None
    with db() as c: return c.execute('SELECT * FROM users WHERE id=? AND active=1',(session['uid'],)).fetchone()

@app.context_processor
def inject():
    u=current_user()
    count=0
    if u:
        with db() as c: count=c.execute('SELECT COUNT(*) n FROM notifications WHERE user_id=? AND is_read=0',(u['id'],)).fetchone()['n']
    return {'user':u,'notification_count':count,'year':datetime.now().year}

def login_required(fn):
    @wraps(fn)
    def wrapper(*a,**kw):
        if not current_user(): flash('Inicia sesión para continuar.','warning'); return redirect(url_for('login'))
        return fn(*a,**kw)
    return wrapper

def roles(*allowed):
    def deco(fn):
        @wraps(fn)
        def wrapper(*a,**kw):
            u=current_user()
            if not u: return redirect(url_for('login'))
            if u['role'] not in allowed: abort(403)
            return fn(*a,**kw)
        return wrapper
    return deco

def notify(uid, body, connection=None):
    # Si ya existe una transacción activa, reutiliza esa conexión.
    # Abrir otra conexión para escribir aquí puede bloquear SQLite.
    if connection is not None:
        connection.execute('INSERT INTO notifications(user_id,body) VALUES(?,?)',(uid,body))
    else:
        with db() as c:
            c.execute('INSERT INTO notifications(user_id,body) VALUES(?,?)',(uid,body))

def audit(action,detail):
    u=current_user()
    with db() as c:c.execute('INSERT INTO audit(actor_id,action,detail) VALUES(?,?,?)',(u['id'] if u else None,action,detail))

@app.route('/')
def home():
    with db() as c:
        jobs=c.execute("SELECT j.*,co.name company FROM jobs j LEFT JOIN companies co ON co.id=j.company_id WHERE j.status='published' ORDER BY j.created_at DESC LIMIT 6").fetchall()
        stats={'jobs':c.execute("SELECT COUNT(*) n FROM jobs WHERE status='published'").fetchone()['n'],'companies':c.execute('SELECT COUNT(*) n FROM companies').fetchone()['n'],'candidates':c.execute("SELECT COUNT(*) n FROM users WHERE role='candidate'").fetchone()['n']}
    return render_template('home.html',jobs=jobs,stats=stats)

@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        name=request.form.get('name','').strip(); email=request.form.get('email','').strip().lower(); password=request.form.get('password',''); role=request.form.get('role','candidate')
        if not name or not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$',email) or len(password)<8 or role not in ('candidate','recruiter'):
            flash('Revisa los datos. La contraseña debe tener al menos 8 caracteres.','danger')
        else:
            try:
                with db() as c:
                    cur=c.execute('INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)',(name,email,generate_password_hash(password),role)); uid=cur.lastrowid
                    if role=='candidate':c.execute('INSERT INTO profiles(user_id) VALUES(?)',(uid,))
                session['uid']=uid
                if role=='recruiter': return redirect(url_for('company_setup'))
                flash('Tu cuenta fue creada correctamente.','success'); return redirect(url_for('dashboard'))
            except sqlite3.IntegrityError: flash('Ese correo ya está registrado.','danger')
    return render_template('auth.html',mode='register')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        with db() as c:u=c.execute('SELECT * FROM users WHERE email=?',(request.form.get('email','').lower(),)).fetchone()
        if u and u['active'] and check_password_hash(u['password'],request.form.get('password','')):
            session.clear();session['uid']=u['id'];return redirect(url_for('dashboard'))
        flash('Correo o contraseña incorrectos, o cuenta inactiva.','danger')
    return render_template('auth.html',mode='login')

@app.route('/logout')
def logout():session.clear();return redirect(url_for('home'))

@app.route('/dashboard')
@login_required
def dashboard():
    u=current_user()
    with db() as c:
        if u['role']=='candidate':
            apps=c.execute('SELECT a.*,j.title,j.location,j.modality,co.name company FROM applications a JOIN jobs j ON j.id=a.job_id LEFT JOIN companies co ON co.id=j.company_id WHERE a.candidate_id=? ORDER BY a.created_at DESC',(u['id'],)).fetchall()
            cvs=c.execute('SELECT * FROM cvs WHERE user_id=? ORDER BY id DESC',(u['id'],)).fetchall()
            profile=c.execute('SELECT * FROM profiles WHERE user_id=?',(u['id'],)).fetchone()
            recs=c.execute("SELECT j.*,co.name company FROM jobs j LEFT JOIN companies co ON co.id=j.company_id WHERE j.status='published' ORDER BY j.created_at DESC LIMIT 4").fetchall()
            return render_template('candidate_dashboard.html',apps=apps,cvs=cvs,profile=profile,recs=recs)
        if u['role']=='recruiter':
            jobs=c.execute('SELECT j.*, (SELECT COUNT(*) FROM applications a WHERE a.job_id=j.id) applicants FROM jobs j WHERE j.recruiter_id=? ORDER BY j.created_at DESC',(u['id'],)).fetchall()
            return render_template('recruiter_dashboard.html',jobs=jobs)
        stats={'users':c.execute('SELECT COUNT(*) n FROM users').fetchone()['n'],'jobs':c.execute('SELECT COUNT(*) n FROM jobs').fetchone()['n'],'apps':c.execute('SELECT COUNT(*) n FROM applications').fetchone()['n'],'companies':c.execute('SELECT COUNT(*) n FROM companies').fetchone()['n']}
        recent=c.execute('SELECT j.*,u.name recruiter FROM jobs j LEFT JOIN users u ON u.id=j.recruiter_id ORDER BY j.created_at DESC LIMIT 8').fetchall()
    return render_template('admin_dashboard.html',stats=stats,recent=recent)

@app.route('/jobs')
def jobs():
    q=request.args.get('q','').strip(); location=request.args.get('location','').strip(); modality=request.args.get('modality','').strip(); sector=request.args.get('sector','').strip()
    sql="SELECT j.*,co.name company FROM jobs j LEFT JOIN companies co ON co.id=j.company_id WHERE j.status='published'"; args=[]
    for field,val in [('j.title || " " || j.description || " " || j.skills',q),('j.location',location),('j.modality',modality),('j.sector',sector)]:
        if val: sql+=f' AND {field} LIKE ?';args.append('%'+val+'%')
    sql+=' ORDER BY j.created_at DESC'
    with db() as c: rows=c.execute(sql,args).fetchall()
    return render_template('jobs.html',jobs=rows,filters={'q':q,'location':location,'modality':modality,'sector':sector})

@app.route('/jobs/<int:job_id>')
def job_detail(job_id):
    with db() as c:
        j=c.execute('SELECT j.*,co.name company,co.description company_description,co.slug company_slug FROM jobs j LEFT JOIN companies co ON co.id=j.company_id WHERE j.id=?',(job_id,)).fetchone()
        if not j:abort(404)
        applied=False
        u=current_user()
        if u and u['role']=='candidate':
            applied=bool(c.execute('SELECT 1 FROM applications WHERE job_id=? AND candidate_id=?',(job_id,u['id'])).fetchone())
            cvs=c.execute('SELECT * FROM cvs WHERE user_id=? ORDER BY id DESC',(u['id'],)).fetchall()
        else:
            cvs=[]
    matching=None
    if u and u['role']=='candidate':
        with db() as c:
            profile=c.execute('SELECT skills FROM profiles WHERE user_id=?',(u['id'],)).fetchone()
        candidate_terms={x.strip().lower() for x in (profile['skills'] if profile else '').split(',') if x.strip()}
        job_terms={x.strip().lower() for x in (j['skills'] or '').split(',') if x.strip()}
        if job_terms:
            matched=sorted(candidate_terms & job_terms)
            matching={'score':round(len(matched)/len(job_terms)*100),'matched':matched,'total':len(job_terms)}
    return render_template('job_detail.html',job=j,applied=applied,cvs=cvs,matching=matching)

@app.route('/jobs/<int:job_id>/apply',methods=['POST'])
@roles('candidate')
def apply(job_id):
    u=current_user()
    with db() as c:
        job=c.execute("SELECT * FROM jobs WHERE id=? AND status='published'",(job_id,)).fetchone()
        cv=c.execute('SELECT * FROM cvs WHERE id=? AND user_id=?',(request.form.get('cv_id'),u['id'])).fetchone()
        if not job or not cv:flash('La vacante o el CV seleccionado no está disponible.','danger')
        else:
            try:
                c.execute('INSERT INTO applications(job_id,candidate_id,cv_id,cv_snapshot) VALUES(?,?,?,?)',(job_id,u['id'],cv['id'],f"{cv['title']} | {cv['summary']} | {cv['skills']}"))
                notify(job['recruiter_id'],f"Nueva postulación para: {job['title']}.", connection=c)
                flash('¡Postulación enviada! Puedes consultar su estado en tu panel.','success')
            except sqlite3.IntegrityError:flash('Ya te postulaste a esta vacante.','warning')
    return redirect(url_for('job_detail',job_id=job_id))

@app.route('/profile',methods=['GET','POST'])
@roles('candidate')
def profile():
    u=current_user()
    with db() as c:
        if request.method=='POST':
            c.execute('UPDATE profiles SET headline=?,location=?,availability=?,modalities=?,skills=?,experience=?,education=? WHERE user_id=?',(request.form.get('headline',''),request.form.get('location',''),request.form.get('availability',''),request.form.get('modalities',''),request.form.get('skills',''),request.form.get('experience',''),request.form.get('education',''),u['id']))
            c.execute('UPDATE users SET name=? WHERE id=?',(request.form.get('name',u['name']),u['id']))
            flash('Perfil actualizado.','success');return redirect(url_for('profile'))
        p=c.execute('SELECT * FROM profiles WHERE user_id=?',(u['id'],)).fetchone()
    return render_template('profile.html',profile=p)

@app.route('/cv',methods=['GET','POST'])
@roles('candidate')
def cv():
    u=current_user()
    with db() as c:
        if request.method=='POST':
            title=request.form.get('title','').strip()
            if title:
                c.execute('INSERT INTO cvs(user_id,title,summary,experience,education,skills) VALUES(?,?,?,?,?,?)',(u['id'],title,request.form.get('summary',''),request.form.get('experience',''),request.form.get('education',''),request.form.get('skills','')))
                flash('CV guardado correctamente.','success')
            return redirect(url_for('cv'))
        cvs=c.execute('SELECT * FROM cvs WHERE user_id=? ORDER BY id DESC',(u['id'],)).fetchall()
    return render_template('cv.html',cvs=cvs)

@app.route('/cv/<int:cv_id>/delete',methods=['POST'])
@roles('candidate')
def delete_cv(cv_id):
    with db() as c:c.execute('DELETE FROM cvs WHERE id=? AND user_id=?',(cv_id,current_user()['id']))
    flash('CV eliminado.','success');return redirect(url_for('cv'))

@app.route('/cv/<int:cv_id>/improve',methods=['POST'])
@roles('candidate')
def improve_cv(cv_id):
    with db() as c:
        cv=c.execute('SELECT * FROM cvs WHERE id=? AND user_id=?',(cv_id,current_user()['id'])).fetchone()
        if cv:
            summary=cv['summary'].strip()
            if summary: improved=summary[0].upper()+summary[1:].rstrip('.')+'. Profesional con enfoque en resultados, organización y aprendizaje continuo.'
            else: improved='Completa tu resumen con tu experiencia, habilidades y el valor que puedes aportar. No agregues información que no puedas demostrar.'
            c.execute('UPDATE cvs SET summary=?,version=version+1 WHERE id=?',(improved,cv_id));flash('Sugerencia aplicada. Revisa el texto antes de usarlo.','success')
    return redirect(url_for('cv'))

@app.route('/company/setup',methods=['GET','POST'])
@roles('recruiter')
def company_setup():
    u=current_user()
    with db() as c:
        company=c.execute('SELECT * FROM companies WHERE owner_id=?',(u['id'],)).fetchone()
        if request.method=='POST':
            name=request.form.get('name','').strip(); slug=re.sub(r'[^a-z0-9]+','-',name.lower()).strip('-')+'-'+str(u['id'])
            if name:
                if company:c.execute('UPDATE companies SET name=?,sector=?,location=?,description=? WHERE id=?',(name,request.form.get('sector',''),request.form.get('location',''),request.form.get('description',''),company['id']))
                else:c.execute('INSERT INTO companies(owner_id,name,sector,location,description,slug) VALUES(?,?,?,?,?,?)',(u['id'],name,request.form.get('sector',''),request.form.get('location',''),request.form.get('description',''),slug))
                flash('Información de empresa guardada.','success');return redirect(url_for('dashboard'))
        company=c.execute('SELECT * FROM companies WHERE owner_id=?',(u['id'],)).fetchone()
    return render_template('company.html',company=company)

@app.route('/jobs/new',methods=['GET','POST'])
@roles('recruiter')
def new_job():
    u=current_user()
    with db() as c:company=c.execute('SELECT * FROM companies WHERE owner_id=?',(u['id'],)).fetchone()
    if not company:flash('Primero registra tu empresa.','warning');return redirect(url_for('company_setup'))
    if request.method=='POST':
        with db() as c:c.execute('INSERT INTO jobs(company_id,recruiter_id,title,description,modality,location,salary_min,salary_max,experience,sector,skills,status) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',(company['id'],u['id'],request.form.get('title',''),request.form.get('description',''),request.form.get('modality','Híbrido'),request.form.get('location',''),int(request.form.get('salary_min') or 0),int(request.form.get('salary_max') or 0),request.form.get('experience','Junior'),company['sector'],request.form.get('skills',''),request.form.get('status','published')))
        audit('CREAR_VACANTE',request.form.get('title',''));flash('Vacante guardada.','success');return redirect(url_for('dashboard'))
    return render_template('job_form.html')

@app.route('/jobs/<int:job_id>/edit',methods=['GET','POST'])
@roles('recruiter')
def edit_job(job_id):
    u=current_user()
    with db() as c:
        j=c.execute('SELECT * FROM jobs WHERE id=? AND recruiter_id=?',(job_id,u['id'])).fetchone()
        if not j:abort(404)
        if request.method=='POST':
            c.execute('UPDATE jobs SET title=?,description=?,modality=?,location=?,salary_min=?,salary_max=?,experience=?,skills=?,status=? WHERE id=?',(request.form.get('title',''),request.form.get('description',''),request.form.get('modality',''),request.form.get('location',''),int(request.form.get('salary_min') or 0),int(request.form.get('salary_max') or 0),request.form.get('experience',''),request.form.get('skills',''),request.form.get('status','published'),job_id))
            flash('Vacante actualizada.','success');return redirect(url_for('dashboard'))
    return render_template('job_form.html',job=j)

@app.route('/applications')
@roles('recruiter')
def employer_apps():
    with db() as c: rows=c.execute('SELECT a.*,u.name candidate,j.title job_title FROM applications a JOIN jobs j ON j.id=a.job_id JOIN users u ON u.id=a.candidate_id WHERE j.recruiter_id=? ORDER BY a.created_at DESC',(current_user()['id'],)).fetchall()
    return render_template('employer_apps.html',applications=rows)

@app.route('/applications/<int:app_id>/status',methods=['POST'])
@roles('recruiter')
def app_status(app_id):
    status=request.form.get('status')
    if status not in ('enviado','visto','entrevista','rechazado','contratado'):abort(400)
    with db() as c:
        row=c.execute('SELECT a.candidate_id,j.recruiter_id,j.title FROM applications a JOIN jobs j ON j.id=a.job_id WHERE a.id=?',(app_id,)).fetchone()
        if not row or row['recruiter_id']!=current_user()['id']:abort(404)
        c.execute('UPDATE applications SET status=? WHERE id=?',(status,app_id));notify(row['candidate_id'],f"Tu postulación para {row['title']} cambió a: {status}.", connection=c)
    flash('Estado actualizado y candidato notificado.','success');return redirect(url_for('employer_apps'))

@app.route('/applications/<int:app_id>/message',methods=['POST'])
@login_required
def message(app_id):
    u=current_user()
    with db() as c:
        a=c.execute('SELECT a.*,j.recruiter_id FROM applications a JOIN jobs j ON j.id=a.job_id WHERE a.id=?',(app_id,)).fetchone()
        if not a or u['id'] not in (a['candidate_id'],a['recruiter_id']) and u['role']!='admin':abort(403)
        body=request.form.get('body','').strip()
        if body:
            c.execute('INSERT INTO messages(application_id,sender_id,body) VALUES(?,?,?)',(app_id,u['id'],body))
            other=a['recruiter_id'] if u['id']==a['candidate_id'] else a['candidate_id'];notify(other,'Tienes un nuevo mensaje relacionado con una postulación.', connection=c)
    flash('Mensaje enviado.','success');return redirect(url_for('messages',app_id=app_id))

@app.route('/applications/<int:app_id>/messages')
@login_required
def messages(app_id):
    u=current_user()
    with db() as c:
        a=c.execute('SELECT a.*,j.title,j.recruiter_id FROM applications a JOIN jobs j ON j.id=a.job_id WHERE a.id=?',(app_id,)).fetchone()
        if not a or u['id'] not in (a['candidate_id'],a['recruiter_id']) and u['role']!='admin':abort(403)
        rows=c.execute('SELECT m.*,u.name sender FROM messages m JOIN users u ON u.id=m.sender_id WHERE application_id=? ORDER BY m.created_at',(app_id,)).fetchall()
        interviews=c.execute('SELECT * FROM interviews WHERE application_id=? ORDER BY id DESC',(app_id,)).fetchall()
    return render_template('messages.html',application=a,messages=rows,interviews=interviews)

@app.route('/alerts',methods=['GET','POST'])
@roles('candidate')
def alerts():
    u=current_user()
    with db() as c:
        if request.method=='POST':c.execute('INSERT INTO alerts(user_id,keyword,location,modality) VALUES(?,?,?,?)',(u['id'],request.form.get('keyword',''),request.form.get('location',''),request.form.get('modality','')));flash('Alerta creada.','success')
        rows=c.execute('SELECT * FROM alerts WHERE user_id=? ORDER BY id DESC',(u['id'],)).fetchall()
    return render_template('alerts.html',alerts=rows)

@app.route('/alerts/<int:alert_id>/toggle',methods=['POST'])
@roles('candidate')
def toggle_alert(alert_id):
    with db() as c:c.execute('UPDATE alerts SET active=1-active WHERE id=? AND user_id=?',(alert_id,current_user()['id']))
    return redirect(url_for('alerts'))

@app.route('/companies/<slug>')
def public_company(slug):
    with db() as c:
        company=c.execute('SELECT * FROM companies WHERE slug=?',(slug,)).fetchone()
        if not company: abort(404)
        jobs=c.execute("SELECT * FROM jobs WHERE company_id=? AND status='published' ORDER BY created_at DESC",(company['id'],)).fetchall()
    return render_template('public_company.html',company=company,jobs=jobs)

@app.route('/applications/<int:app_id>/interview',methods=['POST'])
@roles('recruiter')
def schedule_interview(app_id):
    scheduled=request.form.get('scheduled_at','').strip()
    with db() as c:
        a=c.execute('SELECT a.candidate_id,j.recruiter_id,j.title FROM applications a JOIN jobs j ON j.id=a.job_id WHERE a.id=?',(app_id,)).fetchone()
        if not a or a['recruiter_id']!=current_user()['id']: abort(404)
        if not scheduled: flash('Selecciona una fecha y hora.','warning')
        else:
            c.execute('INSERT INTO interviews(application_id,scheduled_at,status) VALUES(?,?,?)',(app_id,scheduled,'propuesta'))
            notify(a['candidate_id'],f"Se ha propuesto una entrevista para {a['title']}: {scheduled}.", connection=c)
            flash('Entrevista propuesta y candidato notificado.','success')
    return redirect(url_for('messages',app_id=app_id))

@app.route('/notifications')
@login_required
def notifications():
    with db() as c:
        rows=c.execute('SELECT * FROM notifications WHERE user_id=? ORDER BY created_at DESC',(current_user()['id'],)).fetchall()
        c.execute('UPDATE notifications SET is_read=1 WHERE user_id=?',(current_user()['id'],))
    return render_template('notifications.html',notifications=rows)

@app.route('/admin/users')
@roles('admin')
def admin_users():
    with db() as c:users=c.execute('SELECT id,name,email,role,active,created_at FROM users ORDER BY id DESC').fetchall()
    return render_template('admin_users.html',users=users)

@app.route('/admin/users/<int:uid>/toggle',methods=['POST'])
@roles('admin')
def toggle_user(uid):
    if uid==current_user()['id']:flash('No puedes desactivar tu propia cuenta.','warning')
    else:
        with db() as c:c.execute('UPDATE users SET active=1-active WHERE id=?',(uid,))
        audit('CAMBIAR_ESTADO_USUARIO',str(uid));flash('Estado del usuario actualizado.','success')
    return redirect(url_for('admin_users'))

@app.route('/admin/jobs')
@roles('admin')
def admin_jobs():
    with db() as c:rows=c.execute('SELECT j.*,u.name recruiter FROM jobs j LEFT JOIN users u ON u.id=j.recruiter_id ORDER BY j.created_at DESC').fetchall()
    return render_template('admin_jobs.html',jobs=rows)

@app.route('/admin/jobs/<int:job_id>/status',methods=['POST'])
@roles('admin')
def moderate_job(job_id):
    status=request.form.get('status')
    if status not in ('published','paused','closed'):abort(400)
    with db() as c:c.execute('UPDATE jobs SET status=? WHERE id=?',(status,job_id))
    audit('MODERAR_VACANTE',f'{job_id}:{status}');flash('Moderación guardada.','success');return redirect(url_for('admin_jobs'))

@app.route('/admin/export.csv')
@roles('admin')
def export_csv():
    with db() as c:rows=c.execute('SELECT a.id,j.title,u.name candidate,u.email,a.status,a.created_at FROM applications a JOIN jobs j ON j.id=a.job_id JOIN users u ON u.id=a.candidate_id').fetchall()
    output=io.StringIO();w=csv.writer(output);w.writerow(['ID','Vacante','Candidato','Correo','Estado','Fecha'])
    for r in rows:w.writerow(list(r))
    return Response('\ufeff'+output.getvalue(),mimetype='text/csv',headers={'Content-Disposition':'attachment; filename=reporte_postulaciones.csv'})

@app.errorhandler(403)
def forbidden(e):return render_template('error.html',code=403,message='No tienes permisos para acceder a esta sección.'),403
@app.errorhandler(404)
def not_found(e):return render_template('error.html',code=404,message='No encontramos lo que buscas.'),404

init_db()
if __name__=='__main__':app.run(host='127.0.0.1',port=5000,debug=True)
