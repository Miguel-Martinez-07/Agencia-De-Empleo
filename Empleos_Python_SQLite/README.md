# Empleos — Python + SQLite

Plataforma local de búsqueda y gestión de oportunidades laborales, adaptada del proyecto original Empleos. La interfaz se sirve en el navegador y los datos se guardan localmente en SQLite.

## Requisitos
- Windows 10/11, macOS o Linux.
- Python 3.10 o superior.
- Conexión a Internet en el primer inicio para instalar Flask (una sola vez). Después puede ejecutarse sin conexión.

## Inicio rápido en Windows
1. Extrae el ZIP completo en una carpeta.
2. Instala Python 3.10+ desde https://www.python.org/downloads/ y marca **Add Python to PATH**.
3. Haz doble clic en `run.bat`.
4. Espera a que termine la instalación inicial y abre `http://127.0.0.1:5000`.
5. Para cerrar, vuelve a la ventana negra y presiona `CTRL + C`.

La primera ejecución crea `.venv/` y `data/empleos.db` automáticamente. No borres `data/empleos.db` si quieres conservar la información.

## Inicio manual
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Cuentas de demostración
| Rol | Correo | Contraseña |
|---|---|---|
| Administrador | admin@empleos.demo | Admin123* |
| Candidato | candidata@empleos.demo | Demo123* |
| Empresa / reclutador | empresa@empleos.demo | Demo123* |

Se crean automáticamente al iniciar por primera vez. Registra usuarios propios desde **Crear cuenta**.

## Funcionalidades implementadas
- Registro e inicio de sesión con contraseñas cifradas mediante hash y roles.
- Consulta pública de vacantes y filtros por palabra clave, ubicación, modalidad y sector.
- Perfil del candidato y constructor de CV con varias versiones.
- Asistente básico de redacción basado en reglas; no es IA generativa y no inventa experiencia.
- Alta y edición de perfil de empresa.
- Creación, edición, publicación, pausa y cierre de vacantes.
- Postulación única por candidato y vacante, guardando snapshot del CV usado.
- Seguimiento de postulaciones y cambio de estados por el reclutador.
- Mensajería interna por postulación.
- Alertas de empleo guardadas y activables/pausables.
- Notificaciones dentro de la aplicación.
- Panel de administración, moderación de vacantes, activación de usuarios y exportación CSV.
- Base de datos SQLite creada automáticamente.

## Base de datos
Ruta: `data/empleos.db`. Se puede abrir con DB Browser for SQLite. Tablas principales: `users`, `profiles`, `companies`, `jobs`, `cvs`, `applications`, `messages`, `interviews`, `alerts`, `notifications` y `audit`.

## Estructura
```text
Empleos_Python_SQLite/
├── app.py
├── run.bat
├── requirements.txt
├── data/                  # SQLite se crea al ejecutar
├── static/style.css
├── templates/             # Vistas HTML/Jinja
└── docs/                  # Documentación funcional y técnica
```

## Consideraciones para la demostración
- Los datos iniciales son ficticios.
- La plataforma es una versión local de demostración, no un servicio listo para producción.
- El módulo de CV es un constructor manual; la carga y extracción de PDF/DOCX, escaneo antivirus y exportación PDF automatizada quedan como ampliaciones.
- Las recomendaciones son básicas y el asistente de CV usa reglas locales. No hay proveedor externo de IA.
- Las notificaciones son internas; no se envían correos ni SMS.
- OAuth, verificación de correo y recuperación de contraseña no están habilitados.
- Para producción se requiere HTTPS, una clave secreta privada, protección CSRF, copias de seguridad, pruebas de seguridad y revisión legal de privacidad.

## Solución de problemas
- **Python no se reconoce:** reinstala Python marcando Add Python to PATH, o usa `py` desde CMD.
- **El puerto 5000 está ocupado:** cierra la otra aplicación o cambia `port=5000` al final de `app.py`.
- **Olvidaste la contraseña de demo:** la contraseña inicial se crea solo cuando la base de datos está vacía. Para reiniciar datos demo, cierra la app y elimina `data/empleos.db` (esto borra los datos guardados).
- **Error al instalar Flask:** verifica Internet y ejecuta `run.bat` nuevamente.
