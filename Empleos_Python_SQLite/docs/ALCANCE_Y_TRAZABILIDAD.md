# Alcance y trazabilidad de requisitos

Esta entrega es una adaptación local del proyecto base. Se conserva el alcance funcional como referencia, diferenciando las funciones implementadas de los elementos que requieren ampliación.

| Requisito original | Estado en esta adaptación | Observación |
|---|---|---|
| RF-01 Consulta pública de ofertas | Implementado | Listado y detalle de vacantes publicadas |
| RF-02 Perfil de candidato | Implementado | Datos personales/profesionales editables |
| RF-03 Carga PDF/DOCX y parseo | Parcial / pendiente | Esta versión usa constructor manual de CV; no carga documentos |
| RF-04 Constructor guiado de CV | Parcial | Formulario único, varias versiones; no asistente por pasos ni PDF |
| RF-05 Asistente IA | Parcial | Sugerencia local por reglas; no IA generativa |
| RF-06 Gestión de vacantes | Implementado | CRUD básico, estados y permisos de reclutador |
| RF-07 Búsqueda y filtros | Implementado básico | Texto, ubicación, modalidad y sector; sin autocompletado ni paginación |
| RF-08 Postulación y snapshot CV | Implementado básico | Una postulación por candidato/vacante y snapshot textual |
| RF-09 Seguimiento de postulaciones | Implementado | Estados y panel del candidato |
| RF-10 Compatibilidad CV-vacante | Implementado básico | Coincidencia explicable de habilidades; no decide contratación |
| RF-11 Recomendaciones y alertas | Parcial | Alertas se guardan; no hay envío automático ni motor de recomendaciones personalizado |
| RF-12 Perfil público de empresa | Implementado | Perfil público con vacantes activas |
| RF-13 Mensajería y entrevistas | Implementado básico | Mensajes y propuesta de entrevista; sin calendario externo |
| RF-14 Administración y moderación | Implementado básico | KPIs, activación de usuarios, moderación y CSV; no PDF ni auditoría completa |
| RF-15 Notificaciones e i18n | Parcial | Notificaciones internas; interfaz solo español, sin email/push |

## Fuera del alcance de esta entrega
OAuth Google/LinkedIn, verificación y recuperación por correo, carga/parseo de PDF/DOCX, escaneo antivirus, exportación de CV a PDF, envío de email/SMS, push, traducción inglés, motor de búsqueda dedicado, tareas asíncronas, despliegue público, pruebas E2E y cumplimiento legal certificado.

Los requisitos originales completos se conservan en `REQUISITOS_FUNCIONALES.md` y los documentos originales de análisis se mantienen como material de referencia.
