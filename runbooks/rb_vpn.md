# Runbook: Problemas de conexión VPN corporativa

## Cuándo aplicar
Cuando un usuario reporta que no puede conectarse a la VPN corporativa, recibe error de certificado expirado o timeout de conexión.

## Procedimiento de resolución
1. Verificar que el usuario tenga conexión a internet estable fuera de la VPN.
2. Solicitar al usuario que cierre por completo el cliente FortiClient/OpenVPN desde la bandeja del sistema y vuelva a abrirlo.
3. Si aparece el error `CERT_EXPIRED`, indicar al usuario que ingrese al portal de autogestión `https://pki.empresa.local` y descargue un nuevo certificado de usuario.
4. Confirmar que el usuario esté seleccionando el gateway `vpn-ar.empresa.com` (puerto UDP 443).

## Criterio de escalamiento
Si el error persiste tras renovar el certificado o aparece el código `ERR_AUTH_LOCKED`, derivar el ticket al equipo de **Infraestructura y Redes** (`escalate: true`).