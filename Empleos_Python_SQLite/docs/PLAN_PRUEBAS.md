# Plan de pruebas funcionales — Empleos Python + SQLite

## Preparación
- Ejecutar `run.bat` y abrir `http://127.0.0.1:5000`.
- Usar los tres usuarios demo.
- Para una prueba limpia, detener el servidor y borrar `data/empleos.db`; se recrean los datos demo al iniciar.

## Casos de prueba
| ID | Rol | Acción | Resultado esperado |
|---|---|---|---|
| PT-01 | Invitado | Abrir inicio y explorar vacantes | Se muestran vacantes publicadas |
| PT-02 | Invitado | Filtrar por ubicación/modalidad | Se listan coincidencias o mensaje vacío |
| PT-03 | Candidato | Iniciar sesión | Acceso al panel de candidato |
| PT-04 | Candidato | Actualizar perfil | Datos quedan guardados al recargar |
| PT-05 | Candidato | Crear CV | CV aparece en lista |
| PT-06 | Candidato | Postularse a una vacante con CV | Postulación creada y confirmación visible |
| PT-07 | Candidato | Intentar postularse de nuevo | Se bloquea el duplicado |
| PT-08 | Reclutador | Crear vacante | Vacante aparece en panel y búsqueda si está publicada |
| PT-09 | Reclutador | Consultar postulaciones y cambiar estado | Estado se actualiza y genera notificación |
| PT-10 | Candidato/Reclutador | Enviar mensaje | Mensaje persiste en conversación |
| PT-11 | Reclutador | Proponer entrevista | Fecha se guarda y notifica al candidato |
| PT-12 | Administrador | Desactivar usuario o moderar vacante | Estado se actualiza |
| PT-13 | Administrador | Exportar CSV | Descarga archivo con encabezados y postulaciones |
| PT-14 | Invitado | Abrir rutas administrativas | Acceso denegado o redirección a login |

## Verificación técnica ejecutada para esta entrega
- Compilación sintáctica de `app.py` con `python -m py_compile`.
- Revisión estática de las plantillas y rutas.
- La ejecución integral no pudo realizarse en el entorno de construcción porque Flask no está instalado y no hubo acceso de red para instalarlo. La primera ejecución en el equipo del usuario instala Flask automáticamente desde `run.bat`.

## Criterio de aceptación para exposición
Los casos PT-01 a PT-14 deben ejecutarse manualmente en el equipo donde se presentará el proyecto. Registrar capturas y observaciones antes de afirmar que la aplicación ha superado pruebas completas.
