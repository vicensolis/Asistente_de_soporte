# Runbook: Restablecimiento de Segundo Factor de Autenticación (MFA)

## Cuándo aplicar
Cuando un usuario cambió de teléfono celular, perdió el dispositivo o no recibe los códigos de verificación en Microsoft Authenticator / Google Authenticator.

## Procedimiento de resolución
1. Validar la identidad del usuario mediante una videollamada breve con su supervisor directo o presentando documento en mesa de ayuda.
2. Ingresar al panel de administración de identidad (`Entra ID Admin Center`).
3. Buscar al usuario, ir a la pestaña **Métodos de autenticación** y hacer clic en **Requerir volver a registrar MFA**.
4. Pedir al usuario que inicie sesión en `https://aka.ms/mfasetup` desde una ventana de incógnito y escanee el nuevo código QR.

## Criterio de escalamiento
Si el usuario reporta alertas de aprobación MFA que él no inició (posible fatiga de MFA o compromiso de cuenta), escalar de inmediato al **SOC / Equipo de Ciberseguridad** (`escalate: true`).