# Guion sugerido para presentar Empleos

Duración aproximada: 7–10 minutos.

## 1. Introducción
Empleos es una plataforma que conecta candidatos con empresas. Permite consultar oportunidades, administrar hojas de vida, postularse y gestionar procesos de selección. Esta entrega se ejecuta localmente con Python y SQLite.

## 2. Demostración como candidato
1. Iniciar sesión con `candidata@empleos.demo`.
2. Mostrar el panel y el perfil profesional.
3. Abrir Mi CV y explicar el constructor.
4. Explorar vacantes y utilizar filtros.
5. Entrar a una vacante, mostrar el indicador orientativo de coincidencia y postularse.
6. Regresar al panel para mostrar la postulación y su estado.

## 3. Demostración como empresa
1. Cerrar sesión e ingresar con `empresa@empleos.demo`.
2. Mostrar el panel de reclutador.
3. Publicar una vacante de prueba.
4. Abrir Postulaciones y revisar la postulación enviada por el candidato.
5. Cambiar el estado a entrevista o visto y enviar un mensaje.
6. Proponer una fecha de entrevista.

## 4. Demostración como administrador
1. Cerrar sesión e ingresar con `admin@empleos.demo`.
2. Mostrar las métricas generales.
3. Consultar usuarios y vacantes.
4. Moderar una vacante de prueba.
5. Descargar el reporte CSV.

## 5. Explicación técnica
- Python ejecuta las rutas y reglas de negocio.
- Flask gestiona el servidor local, sesiones y vistas.
- SQLite guarda los datos en un archivo, sin servidor de base de datos aparte.
- HTML/Jinja y CSS construyen la interfaz.

## 6. Cierre
Mencionar las mejoras futuras: carga y exportación de CV, notificaciones por correo, IA conectada, recuperación de contraseña, protección CSRF y pruebas completas de seguridad.

**Consejo:** usa las cuentas y vacantes ficticias incluidas. Antes de iniciar, ejecuta el programa en el computador de exposición y verifica que la dirección local abra correctamente.
