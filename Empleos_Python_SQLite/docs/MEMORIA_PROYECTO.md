# Memoria del proyecto — Empleos

## Identidad
- **Nombre:** Empleos.
- **Tipo:** plataforma web multimodal de empleo.
- **Documento rector inicial:** `PLAN_DE_TRABAJO.md`, versión 1.0, 23/11/2026.
- **Ruta local indicada en el plan:** `C:\Users\Aprendiz\Desktop\Empleos`.
- **Estado:** visión y roadmap iniciales; el plan no demuestra que las fases estén implementadas.

## Visión
Conectar candidatos con empresas y reclutadores, facilitando la búsqueda y publicación de oportunidades, la gestión de perfiles y CV, las postulaciones y herramientas de IA para mejorar currículums y analizar compatibilidad.

## Roles
1. **Candidato:** gestiona perfil y CV, busca ofertas, se postula y consulta el estado.
2. **Empresa/Reclutador:** gestiona la empresa, publica vacantes y administra candidatos; se contempla soporte multi-reclutador.
3. **Administrador:** modera usuarios y ofertas, consulta analítica y configura la plataforma.
4. **Invitado:** consulta ofertas públicas con capacidades limitadas.

## Funcionalidades previstas
- Modalidades y filtros laborales combinables.
- Carga PDF/DOCX y parseo de CV.
- Constructor guiado de CV, plantillas y exportación PDF.
- Asistente IA para redacción y optimización ATS sin alterar hechos.
- Versionado de CV por postulación.
- Búsqueda con autocompletado y filtros.
- Recomendaciones y alertas.
- Postulación y seguimiento: enviado, visto, entrevista, rechazado, contratado.
- Mensajería y programación de entrevistas.
- Perfil público de empresa y vacantes activas.
- Paneles, KPIs, moderación y reportes.
- Autenticación email/contraseña y OAuth Google/LinkedIn propuestos; verificación y recuperación.
- Notificaciones email/in-app y push opcional.
- Español/inglés, modo oscuro y accesibilidad WCAG 2.1 AA.

## Modalidades laborales contempladas
Tiempo completo, medio tiempo, remoto, híbrido, presencial, freelance, contrato, proyecto, temporal, estacional, prácticas y aprendizaje. No asumir que todas son mutuamente excluyentes: validar reglas de negocio y modelado.

## Stack sugerido, no confirmado
- Frontend: Next.js, React, Tailwind CSS, shadcn/ui.
- Backend: NestJS/Node.js **o** FastAPI/Python.
- Datos: PostgreSQL y Redis.
- Búsqueda: Elasticsearch **o** Meilisearch.
- Archivos: almacenamiento S3 compatible; MinIO en desarrollo.
- IA: OpenAI o modelos open-source.
- Colas: BullMQ **o** Celery.
- Auth: JWT/OAuth2; NextAuth/Passport mencionados en el plan.
- Infra: Docker/Compose; Kubernetes o PaaS en producción.
- CI/CD: GitHub Actions. Observabilidad: Sentry, Prometheus/Grafana.

**Regla:** confirmar el stack real en el repositorio y registrar la decisión antes de tratar una opción como definitiva.

## Roadmap propuesto
- Fase 0 (semanas 1–3): descubrimiento, investigación, personas, journeys, wireframes, modelo de datos y API.
- Fase 1 (4–6): repositorio, CI/CD, autenticación, roles, base de datos y migraciones.
- Fase 2 (7–10): CV, perfiles, parseo, constructor, asistente IA y PDF.
- Fase 3 (11–14): CRUD de vacantes, búsqueda y recomendaciones básicas.
- Fase 4 (15–18): postulaciones, seguimiento, matching y mensajería.
- Fase 5 (19–22): alertas, dashboards, analítica y moderación.
- Fase 6 (23–26): QA, seguridad, rendimiento, despliegue y monitoreo.
- Fase 7: iteración continua.

Duración orientativa del MVP: aproximadamente 26 semanas. Revalidar alcance y cronograma con el equipo.

## Riesgos identificados en el plan
- Parseo inexacto de CV: librerías probadas, validación y corrección manual.
- Ofertas fraudulentas: verificación, moderación y reportes.
- Baja adopción: alianzas y lanzamiento.
- Privacidad de CV: consentimiento, cifrado y cumplimiento normativo.
- Escalabilidad: servicios stateless, caché, colas y monitoreo.

## KPIs propuestos
Usuarios registrados por tipo, CV creados/cargados, ofertas activas, tasa de postulación, conversión/contratación, tiempo de cierre, NPS y retención a 30/90 días.

## Reglas de memoria
- Esta memoria recoge la propuesta del plan, no confirma implementaciones.
- Registrar decisiones aprobadas en `DECISIONES_TECNICAS.md`.
- Registrar progreso verificable en `ESTADO_PROYECTO.md`.
- No almacenar contraseñas, tokens, CV reales ni datos personales sensibles en documentos de contexto.
