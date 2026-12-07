# Estado del proyecto — Empleos Python + SQLite

Fecha de adaptación: 07/12/2026.

## Resumen
- Estado: **versión demostrativa local preparada; ejecución integral pendiente de validación en el equipo destino**.
- Stack: Python + Flask + SQLite + HTML/Jinja + CSS.
- Ejecución: `run.bat` en Windows.
- Base de datos: `data/empleos.db`, creada al iniciar.

## Módulos
| Módulo | Estado | Evidencia |
|---|---|---|
| Registro, login y roles | Implementado | `app.py`, tabla users |
| Perfil candidato | Implementado | ruta `/profile` |
| Constructor de CV | Implementado básico | ruta `/cv` |
| Asistente de redacción | Básico por reglas | `/cv/<id>/improve` |
| Empresa y reclutador | Implementado | `/company/setup` |
| Vacantes y filtros | Implementado | `/jobs`, `/jobs/new`, edición |
| Postulaciones | Implementado | `/jobs/<id>/apply` |
| Seguimiento | Implementado | panel candidato y estados reclutador |
| Matching | Básico por habilidades | detalle de vacante |
| Alertas | Persistencia básica | `/alerts` |
| Perfil público empresa | Implementado | `/companies/<slug>` |
| Mensajes y entrevistas | Implementado básico | conversación por postulación |
| Notificaciones | Internas | `/notifications` |
| Administración | Implementado básico | usuarios, moderación, CSV |

## Pendiente / limitado
Carga y parseo PDF/DOCX, exportación PDF del CV, proveedor IA, email, OAuth, verificación de cuenta, recuperación de contraseña, interfaz inglés, push, búsqueda dedicada, paginación, protección CSRF, pruebas E2E, auditoría completa y despliegue público.

## Verificación de entrega
- `app.py` compila mediante `python -m py_compile`.
- Se revisó la estructura de rutas y vistas.
- No se pudo iniciar Flask en el entorno de empaquetado porque no había conectividad para instalar la dependencia. La guía y el `run.bat` instalan Flask en el primer inicio del equipo destino.
- Ejecutar los casos de `PLAN_PRUEBAS.md` en el computador donde se hará la exposición antes de presentar como validación final.
