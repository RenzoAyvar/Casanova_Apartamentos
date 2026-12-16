# Evidencias del Harness

Toda evidencia se vincula a una entrega, ID de ejecución y criterio de aceptación cuando corresponda. Mantener evidencia original de PR1 inalterada para preservar la línea base; no reemplazarla por reportes posteriores.

## Tipos y organización
Usar nombres estables, por ejemplo:
- `PR1/pytest-<run-id>.txt`, `PR1/vitest-<run-id>.txt`
- `PR1/zap-original-<run-id>` y `PR1/manual-original-<hallazgo-id>`
- `PR1/hallazgos-iniciales.md` con IDs, severidad, área/URL local, pasos, evidencia, impacto y estado inicial
- `PR2/zap-original-<run-id>` y `PR2/regresion-<run-id>.txt`
- `PR2/comparacion-hallazgos.md` con estado inicial/final por ID, mitigación, evidencia posterior, falsos positivos justificados y riesgos pendientes

## Originales y sanitización
Conservar los archivos originales completos en una ubicación controlada y de acceso adecuado. Si el original contiene secretos, cookies, tokens, datos personales u otros datos sensibles, no versionarlo: preservarlo de forma segura y registrar ubicación, responsable y hash SHA-256; crear copia sanitizada versionable que mantenga la información necesaria para verificar el hallazgo. Nunca modificar el original para sanitizarlo. La evidencia en el repositorio no debe incluir secretos ni datos reales sensibles.

## Trazabilidad
Cada archivo debe indicar el ID de ejecución, criterio(s) que respalda, fecha y origen. La comparación PR2 debe referenciar evidencia inicial preservada y evidencia posterior. Si un criterio no requiere artefacto aparte, el registro de ejecución debe explicar cómo se verificó.
