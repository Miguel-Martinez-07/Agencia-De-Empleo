# Arquitectura de la adaptación Python + SQLite

## Objetivo
Mantener el propósito y los módulos del proyecto Empleos, reemplazando la arquitectura distribuida original por una aplicación web local, de instalación sencilla y adecuada para una demostración académica.

## Tecnologías
- **Python 3.10+** como lenguaje principal.
- **Flask** como servidor web y sistema de rutas.
- **SQLite 3** como base de datos relacional local, mediante el módulo `sqlite3` incluido en Python.
- **Jinja2** (incluido con Flask) para renderizar vistas HTML.
- **HTML5 y CSS3** para interfaz adaptable.
- **Werkzeug** (incluido con Flask) para hash y verificación de contraseñas.

## Arquitectura lógica
1. Presentación: plantillas en `templates/` y estilos en `static/style.css`.
2. Aplicación: rutas, validaciones, autenticación y reglas de negocio en `app.py`.
3. Persistencia: SQLite en `data/empleos.db`.

## Modelo relacional
- `users`: cuenta, correo, hash de contraseña, rol y estado.
- `profiles`: datos profesionales del candidato.
- `companies`: empresa asociada a su propietario/reclutador.
- `jobs`: vacantes y su estado de publicación.
- `cvs`: versiones de hojas de vida construidas por el candidato.
- `applications`: postulación única por pareja vacante-candidato y snapshot del CV.
- `messages`: conversación asociada a una postulación.
- `interviews`: propuestas de entrevista.
- `alerts`: criterios guardados de búsqueda.
- `notifications`: avisos internos por usuario.
- `audit`: registro básico de acciones administrativas.

Las relaciones se implementan con claves foráneas y restricciones `UNIQUE`. La conexión activa `PRAGMA foreign_keys=ON`.

## Roles
- `candidate`: administra perfil y CV, consulta vacantes, postula, revisa sus estados y conversa con la empresa.
- `recruiter`: administra el perfil de empresa, crea y modifica sus vacantes, revisa postulaciones y gestiona conversaciones/entrevistas.
- `admin`: consulta indicadores, administra usuarios, modera vacantes y exporta postulaciones.

## Seguridad implementada y límites
- Contraseñas guardadas como hash mediante Werkzeug; nunca se almacenan en texto plano.
- Sesiones de Flask para identificar al usuario.
- Decoradores de autorización por rol y comprobaciones de propiedad en las rutas de datos.
- Consultas SQL parametrizadas.
- Tamaño máximo de solicitud configurado en 5 MB.
- La versión de demostración no incorpora aún protección CSRF, verificación de correo, OAuth, análisis antivirus, HTTPS ni auditoría de seguridad. No desplegar públicamente sin completar esos controles.

## Decisiones de adaptación
| Original | Adaptación | Motivo |
|---|---|---|
| Next.js | HTML/Jinja + CSS | Evitar proceso de compilación Node para la demo local |
| FastAPI | Flask | Servidor Python compacto |
| PostgreSQL | SQLite | No requiere instalar ni administrar un servidor de BD |
| Redis/Celery | Operaciones síncronas locales | Reducir servicios externos para ejecutar en aula |
| Meilisearch | Consultas SQLite `LIKE` | Búsqueda simple para volumen de demostración |
| MinIO/S3 | Constructor de CV en formularios | Evitar infraestructura de almacenamiento |
| OpenAI opcional | Reglas locales de redacción y coincidencia | No depender de API ni enviar datos personales |
| Docker | `run.bat` | Inicio de un solo paso en Windows |

## Ejecución
`run.bat` crea un entorno virtual, instala Flask y ejecuta `python app.py`. Flask sirve la aplicación en `127.0.0.1:5000`.
