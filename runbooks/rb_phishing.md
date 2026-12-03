# Runbook: Reporte y contención de correos de Phishing

## Cuándo aplicar
Cuando un usuario reporta un correo electrónico sospechoso, enlaces dudosos o adjuntos no solicitados.

## Procedimiento de resolución
1. Indicar al usuario que **no haga clic en ningún enlace**, no descargue archivos adjuntos y no responda al remitente.
2. Pedirle que reenvíe el correo sospechoso **como archivo adjunto (`.eml` o `.msg`)** a `phishing@empresa.com` y luego lo elimine de su bandeja de entrada.
3. Si el usuario solo recibió el correo pero no interactuó con él, confirmar la recepción y cerrar el ticket una vez bloqueado el remitente.

## Criterio de escalamiento
Si el usuario **hizo clic en el enlace, descargó un adjunto o ingresó sus credenciales** en una página falsa, aislar el equipo de la red de inmediato y escalar urgente al **SOC L1 / Respuesta a Incidentes** (`escalate: true`).