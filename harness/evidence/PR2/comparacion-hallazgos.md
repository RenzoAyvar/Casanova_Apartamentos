# Comparación de hallazgos PR1 / PR2

| ID | Hallazgo / evidencia inicial | Resultado PR2 | Retest/evidencia | Estado |
|---|---|---|---|---|
| CSRF-RCV-001 | Recuperación accedía `record.csrf_token` ausente del modelo `AdminSession`; confirmado por revisión de código. ZAP no ejecutado en PR1. | Recuperación genera token impredecible, persiste solo SHA-256 en `csrf_hash`, aplica rotación invalidando el anterior y responde `Cache-Control: no-store`. Mutaciones mantienen validación backend. | 8 pruebas Pytest específicas de login/recuperación/restauración/uso/rotación/token inválido/otra sesión/sesión caducada o revocada/logout; pasan dentro de suite final de 17. | Corregido y retesteado; no equivale a ZAP.
| NPM-DEV-001 | Reporte original PR1: `@vitest/mocker` con dos avisos moderados. | Actual instalado `@vitest/mocker@3.2.7`. Auditoría actual sigue alertando. Actualización sugerida requiere Vitest 5.1.2 (major); no se aplicó. | `npm-audit.txt`, `npm-versions.txt`; Vitest 3 tests pasan. | Alerta pendiente; alcance desarrollo.
| NPM-DEV-002 | Reporte original PR1: `tinypool` dentro de los avisos críticos de desarrollo. | Actual instalado `tinypool@1.1.1`; auditoría actual sigue alertando. No se forzó actualización mayor. | `npm-audit.txt`, `npm-versions.txt`; Vitest 3 tests pasan. | Alerta pendiente; alcance desarrollo.
| ZAP-BASELINE / ZAP-PR2 | ZAP inicial no ejecutado, sin reporte. | ZAP posterior no ejecutado; sin comparación automatizada inicial/final. | No hay reporte ZAP. | No ejecutado; criterio de seguridad pendiente.

## Auditoría de dependencias
`npm audit`: 3 alertas (1 moderada, 2 críticas), todas en dependencias de desarrollo de Vitest/transitivas. `npm audit --omit=dev`: 0 vulnerabilidades reportadas. No se afirma que alertas de desarrollo estén mitigadas ni sean inexplotables en el entorno de desarrollo.

## Pruebas manuales
La evidencia manual inicial de PR1 permanece inalterada. No se ejecutó repetición manual de pentest en PR2; la suite automatizada no se presenta como prueba manual.
