# Runbook: Solicitud de permisos de Administrador Local y Credenciales

## Cuándo aplicar
Cuando un usuario solicita permisos elevados en su estación de trabajo para instalar software o consulta sobre cuentas administrativas.

## Procedimiento de resolución
1. Verificar que el software solicitado figure en el catálogo de aplicaciones aprobadas por Seguridad Informática.
2. Indicar al usuario que cargue la solicitud formal en el portal de gestión de identidades (`https://iam.empresa.local`) indicando el motivo y la duración (máximo 4 horas temporales).
3. **Política estricta de credenciales:** Bajo ninguna circunstancia el soporte técnico almacena, consulta ni entrega contraseñas, tokens o credenciales de administrador o servicio por ticket, correo o chat. Todas las credenciales privilegiadas están protegidas en la bóveda corporativa (PAM) y requieren flujo de aprobación formal.

## Criterio de escalamiento
Si el usuario requiere permisos permanentes o acceso a servidores productivos, escalar el ticket al área de **IAM / Seguridad de la Información** (`escalate: true`).