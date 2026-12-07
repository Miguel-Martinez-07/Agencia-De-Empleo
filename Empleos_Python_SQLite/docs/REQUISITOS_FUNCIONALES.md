# Requisitos funcionales — Empleos

Documento base para validación con stakeholders. Cada requisito incluye actor, precondiciones, flujo principal, excepciones, permisos y criterios de aceptación.

---

## RF-01 — Consulta pública de ofertas (invitado)

- **Actor:** Invitado.
- **Precondiciones:** Ninguna.
- **Flujo principal:** El invitado accede a la página de ofertas, aplica filtros básicos (modalidad, ubicación, sector) y visualiza el listado con título, empresa, modalidad y ubicación.
- **Excepciones:** Si no hay resultados, se muestra mensaje y sugerencias de filtros.
- **Permisos:** Solo lectura de ofertas públicas y perfil público de empresa.
- **Criterios de aceptación:** Listado carga en < 2 s; filtros actualizan resultados sin recarga completa; no se expone contacto directo de candidatos.

## RF-02 — Gestión de perfil de candidato

- **Actor:** Candidato autenticado.
- **Precondiciones:** Sesión activa con rol candidato.
- **Flujo principal:** El candidato edita datos personales, ubicación, disponibilidad, modalidades preferidas, habilidades, idiomas y experiencia; guarda cambios.
- **Excepciones:** Validación de campos obligatorios; error de red muestra reintento.
- **Permisos:** Solo el propio candidato (y admin en moderación) puede editar.
- **Criterios de aceptación:** Cambios persisten y se reflejan en recomendaciones; validación en cliente y servidor.

## RF-03 — Carga de CV (PDF/DOCX)

- **Actor:** Candidato autenticado.
- **Precondiciones:** Sesión activa.
- **Flujo principal:** El candidato sube un archivo PDF o DOCX; el sistema valida tipo/tamaño, almacena y dispara parseo asíncrono; notifica al terminar.
- **Excepciones:** Archivo inválido o > tamaño máximo rechazado con mensaje; fallo de parseo deja CV cargado para edición manual.
- **Permisos:** Solo el propietario.
- **Criterios de aceptación:** Acepta PDF/DOCX hasta 5 MB; virus scanning; datos parseados editables antes de guardar.

## RF-04 — Constructor guiado de CV

- **Actor:** Candidato autenticado.
- **Precondiciones:** Sesión activa.
- **Flujo principal:** Flujo paso a paso: datos personales, experiencia, educación, habilidades, idiomas, certificaciones; vista previa y guardado.
- **Excepciones:** Permitir guardar borrador; validación por sección.
- **Permisos:** Solo el propietario.
- **Criterios de aceptación:** CV exportable a PDF; plantillas intercambiables sin perder datos.

## RF-05 — Asistente IA de mejora de redacción

- **Actor:** Candidato autenticado.
- **Precondiciones:** CV con contenido.
- **Flujo principal:** El candidato solicita sugerencias; el asistente propone mejoras de redacción (verbos de acción, claridad) sin inventar datos; el candidato acepta/rechaza.
- **Excepciones:** Si el modelo falla, se informa y se permite edición manual.
- **Permisos:** Solo el propietario.
- **Criterios de aceptación:** Sugerencias nunca añaden experiencia/estudios/certificaciones no presentes; cambios requieren confirmación humana; trazabilidad de cambios.

## RF-06 — Gestión de vacantes por empresa/reclutador

- **Actor:** Reclutador autenticado asociado a empresa.
- **Precondiciones:** Empresa verificada.
- **Flujo principal:** Crear/editar/publicar/cerrar vacante con título, descripción, modalidad(es), ubicación, salario, requisitos, fecha de cierre.
- **Excepciones:** Validación de campos; moderación puede suspender vacante.
- **Permisos:** Reclutador de la empresa; admin modera.
- **Criterios de aceptación:** Vacante visible públicamente al publicar; estados (borrador, publicada, pausada, cerrada).

## RF-07 — Búsqueda y filtros de ofertas

- **Actor:** Todos (invitado/candidato/empresa/admin).
- **Precondiciones:** Ninguna para búsqueda básica.
- **Flujo principal:** Búsqueda por texto con autocompletado y filtros: modalidad, ubicación, salario, experiencia, sector; ordenamiento.
- **Excepciones:** Filtros inválidos se ignoran con aviso.
- **Permisos:** Lectura pública; filtros avanzados para autenticados si se define.
- **Criterios de aceptación:** Resultados relevantes; paginación; tiempo de respuesta < 500 ms (p95).

## RF-08 — Postulación con versión de CV seleccionada

- **Actor:** Candidato autenticado.
- **Precondiciones:** Vacante publicada; candidato tiene al menos un CV.
- **Flujo principal:** El candidato selecciona CV y postula; se registra postulación con snapshot del CV.
- **Excepciones:** Duplicado de postulación bloqueado; vacante cerrada impide postular.
- **Permisos:** Solo el candidato.
- **Criterios de aceptación:** Confirmación de envío; estado inicial "enviado"; CV versionado inmutable.

## RF-09 — Consulta de estado de postulaciones

- **Actor:** Candidato autenticado.
- **Precondiciones:** Sesión activa.
- **Flujo principal:** El candidato ve listado de postulaciones con estado: enviado, visto, entrevista, rechazado, contratado.
- **Excepciones:** Sin postulaciones muestra CTA para buscar.
- **Permisos:** Solo el propietario.
- **Criterios de aceptación:** Estados actualizados por la empresa; notificación al cambiar.

## RF-10 — Compatibilidad CV ↔ vacante

- **Actor:** Candidato / Reclutador.
- **Precondiciones:** CV parseado y vacante publicada.
- **Flujo principal:** El sistema calcula score de compatibilidad y explica factores (habilidades coincidentes, experiencia, etc.).
- **Excepciones:** Si faltan datos, score parcial con aviso.
- **Permisos:** Candidato ve su score; reclutador ve scores de postulantes.
- **Criterios de aceptación:** Explicación legible; no se usa como decisión automática de contratación; revisión humana.

## RF-11 — Recomendaciones y alertas

- **Actor:** Candidato autenticado.
- **Precondiciones:** Perfil/CV con datos suficientes.
- **Flujo principal:** El sistema recomienda vacantes y permite crear alertas por criterios; envía notificaciones.
- **Excepciones:** Sin datos suficientes, solicita completar perfil.
- **Permisos:** Solo el propietario gestiona sus alertas.
- **Criterios de aceptación:** Recomendaciones explicables; opción de desactivar alertas.

## RF-12 — Perfil público de empresa

- **Actor:** Invitado / Candidato.
- **Precondiciones:** Empresa con perfil completo.
- **Flujo principal:** Página pública con descripción, sector, ubicación, vacantes activas.
- **Excepciones:** Empresa suspendida no visible.
- **Permisos:** Lectura pública.
- **Criterios de aceptación:** SEO básico; enlace a vacantes activas.

## RF-13 — Mensajería y programación de entrevistas

- **Actor:** Candidato y Reclutador.
- **Precondiciones:** Postulación existente.
- **Flujo principal:** Mensajes dentro de la postulación; propuesta/confirmación de fecha de entrevista.
- **Excepciones:** Bloqueo por moderación; límite de mensajes.
- **Permisos:** Solo participantes de la postulación.
- **Criterios de aceptación:** Historial persistente; notificación por email/in-app.

## RF-14 — Administración y moderación

- **Actor:** Administrador.
- **Precondiciones:** Sesión con rol admin.
- **Flujo principal:** Moderar usuarios/ofertas, suspender, consultar KPIs y reportes exportables.
- **Excepciones:** Acciones críticas requieren confirmación.
- **Permisos:** Solo admin.
- **Criterios de aceptación:** Auditoría de acciones; reportes exportables (CSV/PDF).

## RF-15 — Notificaciones e i18n

- **Actor:** Todos los usuarios.
- **Precondiciones:** Preferencias configuradas.
- **Flujo principal:** Notificaciones email/in-app; cambio de idioma español/inglés.
- **Excepciones:** Fallo de envío se reintenta; fallback al idioma por defecto.
- **Permisos:** Usuario gestiona sus preferencias.
- **Criterios de aceptación:** Plantillas por idioma; accesibilidad WCAG 2.1 AA.

---

## Notas
- Cada requisito debe validarse con stakeholders antes de considerarse aprobado.
- Los criterios de rendimiento cuantitativos se definirán en RNF.