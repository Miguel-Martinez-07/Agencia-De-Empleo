# Modelo de datos — adaptación SQLite

El modelo conserva las entidades centrales del documento de análisis original y las implementa en SQLite.

## Entidades y campos principales

- **users**: id, name, email único, password (hash), role, active, created_at.
- **profiles**: user_id único, headline, location, availability, modalities, skills, experience, education.
- **companies**: owner_id, name, sector, location, description, slug único.
- **jobs**: company_id, recruiter_id, title, description, modality, location, salary_min, salary_max, experience, sector, skills, status, created_at, closes_at.
- **cvs**: user_id, title, summary, experience, education, skills, version, created_at.
- **applications**: job_id, candidate_id, cv_id, cv_snapshot, status, created_at. Restricción UNIQUE(job_id, candidate_id).
- **messages**: application_id, sender_id, body, created_at.
- **interviews**: application_id, scheduled_at, status.
- **alerts**: user_id, keyword, location, modality, active.
- **notifications**: user_id, body, is_read, created_at.
- **audit**: actor_id, action, detail, created_at.

## Relaciones
- Usuario 1:1 perfil (para candidato).
- Usuario reclutador 1:N empresas (la interfaz de esta versión administra una empresa por propietario).
- Empresa 1:N vacantes.
- Usuario candidato 1:N CV.
- Vacante 1:N postulaciones.
- Candidato 1:N postulaciones.
- Postulación 1:N mensajes y entrevistas.
- Usuario candidato 1:N alertas y notificaciones.

## Integridad
Las claves foráneas se activan por conexión con `PRAGMA foreign_keys=ON`. Email y slug son únicos. La pareja vacante-candidato no puede repetirse. Las consultas usan parámetros.

## Diferencias frente al modelo conceptual original
SQLite utiliza tipos dinámicos y no JSONB; los arrays se representan como texto separado por comas en esta versión sencilla. El snapshot de CV es texto legible, no un documento JSON inmutable avanzado. Para producción se recomienda normalizar habilidades, idiomas y modalidades en tablas relacionadas y diseñar migraciones versionadas.
