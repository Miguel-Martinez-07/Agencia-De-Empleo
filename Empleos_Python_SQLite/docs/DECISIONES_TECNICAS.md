# Registro de decisiones técnicas (ADR)

Registra aquí decisiones duraderas. No conviertas recomendaciones en decisiones aprobadas sin validación.

## Estado de decisiones
| ID | Tema | Estado | Decisión | Justificación |
|---|---|---|---|---|
| ADR-000 | Stack tecnológico | Aprobada | Next.js (frontend) + FastAPI (backend) + PostgreSQL + Redis + Meilisearch + Celery | Elegido por el equipo: mejor soporte para IA/ML y parseo de CV en Python, manteniendo frontend TS. |
| ADR-001 | IA para asistente de CV | Aprobada | OpenAI configurable con fallback a reglas | Mejora de redacción sin inventar datos; revisión humana. |

## ADR-000 — Stack tecnológico
- Fecha: 23/11/2026
- Estado: Aprobada.
- Contexto y problema: El plan proponía alternativas (NestJS/FastAPI, Elasticsearch/Meilisearch, BullMQ/Celery) sin decisión firme.
- Opciones consideradas:
  1. Next.js + NestJS + PostgreSQL + Redis + Meilisearch + BullMQ (todo TS).
  2. Next.js + FastAPI + PostgreSQL + Redis + Meilisearch + Celery (TS frontend + Python backend).
  3. Next.js + NestJS + PostgreSQL + Redis + Elasticsearch + BullMQ.
- Decisión: Opción 2 — Next.js + FastAPI + PostgreSQL + Redis + Meilisearch + Celery.
- Justificación: Mejor soporte para IA/ML y parseo de CV en Python; Meilisearch más simple de operar que Elasticsearch para el MVP; Celery maduro para tareas asíncronas de parseo/emails.
- Consecuencias y riesgos: Dos lenguajes (TS/Python) aumentan complejidad de tooling; mitigar con contratos OpenAPI y tipos compartidos. Meilisearch puede requerir migración si escala mucho.
- Componentes complementarios (no alternativos): Tailwind CSS + shadcn/ui (UI), JWT/OAuth2 (auth), S3 compatible/MinIO en dev (archivos), OpenAI o modelos open-source (IA), Docker/Compose (infra), GitHub Actions (CI/CD), Sentry + Prometheus/Grafana (observabilidad).
- Aprobado por: usuario.

## ADR-001 — Proveedor de IA para asistente de CV
- Fecha: 07/12/2026
- Estado: Aprobada.
- Contexto y problema: El asistente de CV necesitaba mejorar redacción sin inventar datos del candidato.
- Opciones consideradas: OpenAI, modelos open-source auto-hospedados, solo reglas locales.
- Decisión: OpenAI configurable por `OPENAI_API_KEY` / `OPENAI_MODEL`, con fallback a reglas locales si no hay clave o falla.
- Justificación: Implementación rápida; el fallback garantiza funcionamiento sin secretos y sin exponer datos.
- Consecuencias y riesgos: Coste por uso y dependencia externa; mitigado con límite de texto y revisión humana obligatoria. Nunca se inventan hechos del candidato.
- Aprobado por: usuario.

## Plantilla para nuevas decisiones
### ADR-XXX — Título
- Fecha:
- Estado: Propuesta / Aprobada / Rechazada / Sustituida.
- Contexto y problema:
- Opciones consideradas:
- Decisión:
- Justificación:
- Consecuencias y riesgos:
- Aprobado por:


## ADR-002 — Persistencia y autorización de notificaciones
- **Fecha:** 07/12/2026
- **Estado:** Implementado.
- **Decisión:** Persistir notificaciones en PostgreSQL, asociarlas a un usuario, exponer la consulta solo para la sesión autenticada y permitir el envío a terceros únicamente a administradores. El usuario autenticado puede marcar como leídas únicamente sus propias notificaciones.
- **Motivo:** El almacenamiento en memoria se perdía al reiniciar el proceso y permitía consultar datos de otros usuarios mediante un parámetro libre.
- **Migración:** `apps/api/migrations/versions/0002_notifications.py`.
- **Pendiente:** Generar notificaciones automáticamente desde eventos de postulaciones, entrevistas y mensajería; definir política de retención y preferencias de notificación.
