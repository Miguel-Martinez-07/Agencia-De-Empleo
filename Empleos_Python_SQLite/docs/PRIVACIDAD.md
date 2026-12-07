# Privacidad y protección de datos — borrador

> Documento informativo. Requiere revisión especializada conforme a la normativa aplicable en Colombia.

## Finalidades
- Gestionar cuentas y perfiles de candidatos y empresas.
- Procesar CVs y postulaciones.
- Generar recomendaciones y alertas de empleo.
- Enviar notificaciones de mensajes, entrevistas y cambios de estado.

## Datos tratados
- Datos de cuenta: email, hash de contraseña, rol, estado de verificación.
- Perfil: nombre, ubicación, preferencias, habilidades.
- CV: archivo y datos extraídos, con revisión humana.
- Postulaciones, mensajes y entrevistas.

## Consentimiento
El sistema registra consentimientos por finalidad mediante `/api/v1/privacy/consent`.

## Minimización
- No se almacenan contraseñas en texto plano.
- No se registran CVs reales en documentos de contexto.
- No se usan atributos protegidos ni proxies discriminatorios en recomendaciones.

## Retención y derechos
Pendiente de definir con revisión legal: plazos de retención, eliminación, portabilidad, rectificación y oposición.

## Seguridad
- Acceso por roles y autorización en servidor.
- Cifrado en tránsito y almacenamiento seguro de archivos.
- Logs sin secretos ni datos sensibles innecesarios.
- La IA nunca inventa datos del candidato; toda sugerencia requiere revisión humana.
