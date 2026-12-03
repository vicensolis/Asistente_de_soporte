# Runbook: Restauración de archivos en OneDrive y SharePoint

## Cuándo aplicar
Cuando un usuario eliminó por error archivos o carpetas laborales y necesita recuperarlos.

## Procedimiento de resolución
1. Indicar al usuario que ingrese a la versión web de OneDrive o SharePoint y abra la **Papelera de reciclaje** en el menú izquierdo.
2. Seleccionar los archivos eliminados (se conservan hasta 30 días) y presionar **Restaurar**.
3. Si no aparecen en la primera papelera, bajar hasta el final y revisar la **Papelera de reciclaje de segunda etapa** (conserva archivos hasta 93 días desde su eliminación).

## Criterio de escalamiento
Si pasaron más de 93 días desde la eliminación o se requiere restaurar una biblioteca completa por corrupción masiva de archivos, escalar al equipo de **Cloud & Backups** (`escalate: true`).