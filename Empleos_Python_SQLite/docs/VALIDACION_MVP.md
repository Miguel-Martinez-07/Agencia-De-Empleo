# Validación del MVP — Empleos

Fecha: 07/12/2026
Estado: propuesta para validación con stakeholders.

## 1. Objetivo de la validación
Confirmar que el MVP construido resuelve el problema central antes de invertir en iteraciones posteriores:
- Que un candidato pueda crear/editar su CV, buscar vacantes y postularse.
- Que una empresa pueda publicar vacantes y gestionar postulaciones.
- Que la experiencia sea clara, accesible y segura.

## 2. Alcance del MVP a validar
Incluido:
- Autenticación con email/contraseña y RBAC básico.
- Perfil de candidato (modelo base).
- CV: carga PDF/DOCX con parseo, constructor guiado, asistente de redacción por reglas.
- Vacantes: CRUD y publicación con búsqueda/filtros.
- Postulaciones con seguimiento de estado.
- Alertas y recomendaciones básicas.
- Mensajería y entrevistas.
- Notificaciones (base).
- Panel admin con KPIs básicos.
- Frontend responsive, i18n es/en, accesibilidad básica.
- CI/CD, contenedores, observabilidad y pruebas.

No incluido / pendiente:
- OAuth Google/LinkedIn, verificación de email y recuperación de contraseña.
- IA generativa real (proveedor pendiente de ADR).
- Almacenamiento real de CV y versionado por postulación.
- Reportes exportables.
- Auditoría OWASP completa y pruebas E2E.
- Despliegue a producción.

## 3. Participantes sugeridos
- 5–8 candidatos (distintos niveles de experiencia y modalidades preferidas).
- 2–3 empresas/reclutadores.
- 1 administrador.
- Product Owner y equipo técnico.

## 4. Guion de validación por rol

### Candidato
1. Registrarse e iniciar sesión.
2. Completar perfil y preferencias de modalidad.
3. Cargar CV PDF/DOCX o crear uno con el constructor.
4. Solicitar sugerencias de redacción y aceptar/rechazar.
5. Buscar vacantes por modalidad y postularse.
6. Consultar estado de postulación y recibir una notificación.

### Empresa / Reclutador
1. Crear empresa y publicar una vacante.
2. Verificar que aparece en búsqueda.
3. Revisar postulaciones y cambiar estados.
4. Enviar mensaje y proponer entrevista.

### Administrador
1. Consultar KPIs.
2. Moderar un usuario/oferta de prueba.
3. Revisar métricas en `/metrics`.

## 5. Criterios de éxito
| Criterio | Meta sugerida |
|---|---|
| Candidatos que completan perfil + CV | ≥ 70% |
| Candidatos que se postulan al menos una vez | ≥ 50% |
| Empresas que publican una vacante | 100% de las invitadas |
| Comprensión del flujo sin ayuda | ≥ 80% |
| Satisfacción (escala 1–5) | ≥ 4 |
| Fallos bloqueantes durante la sesión | 0 |

## 6. Preguntas clave para stakeholders
1. ¿El alcance del MVP es suficiente para validar valor o falta algo crítico?
2. ¿Qué modalidades laborales son prioritarias para el primer lanzamiento?
3. ¿Se requiere soporte para Colombia exclusivamente o para varios países desde el inicio?
4. ¿Qué proveedor de IA se autoriza y bajo qué políticas de privacidad?
5. ¿Qué normativa de datos personales aplica y quién revisa consentimientos?
6. ¿Qué métricas de negocio son obligatorias para el go/no-go?

## 7. Riesgos a confirmar
- Parseo de CV con formatos complejos.
- Calidad percibida del asistente de redacción sin IA generativa.
- Dependencia de Docker/servicios externos para demo.
- Datos personales en entornos de prueba (usar datos ficticios).

## 8. Salida de la validación
- Documento de hallazgos con severidad.
- Backlog priorizado para Fase 7.
- Decisión: avanzar, ajustar alcance o pivote.
- Actualización de `ESTADO_PROYECTO.md` y `DECISIONES_TECNICAS.md`.

> Nota: usar únicamente datos ficticios durante la validación. No registrar CV reales ni información sensible.
