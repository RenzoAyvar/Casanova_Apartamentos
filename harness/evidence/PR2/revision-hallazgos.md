# Revisión de hallazgos para PR2

Fecha de revisión: 2026-12-15 (America/Lima).

## CSRF-RCV-001 — Recuperación CSRF accedía a atributo inexistente
- Hallazgo confirmado por inspección: el endpoint `GET /api/auth/csrf` leía `record.csrf_token`, mientras `AdminSession` contiene solamente `csrf_hash`. En una sesión administrativa vigente, la recuperación provocaba error interno.
- Corrección: generar un token aleatorio `secrets.token_urlsafe(32)`, guardar solo `SHA-256(token)` en `csrf_hash` con la sesión de solicitud y devolver token con `Cache-Control: no-store`. Cada recuperación sobrescribe hash previo; operaciones mutantes comparan hash en backend.
- Estado: corregido y retesteado mediante Pytest/TestClient/SQLite; ver `regresion-backend.txt` y `comparacion-hallazgos.md`.
- Límite: no hubo ZAP inicial ni posterior, por lo que no se atribuye este resultado a un pentest.

## NPM-DEV-001 — `@vitest/mocker` en Vitest
- npm audit actual identifica dos advisories moderados para versión `3.2.7`, mediante GHSA-82fw-gwwq-j7x9 y GHSA-qxg6-89mg-rqv8.
- Impacto reportado por npm corresponde a herramienta de pruebas/desarrollo; no es una dependencia de producción.
- Estado: alerta pendiente de evaluación/actualización. `npm audit fix --force` propone Vitest `5.1.2`, actualización mayor. Vitest 4.1.x requiere Node 20+, mientras el entorno disponible es Node 18.20.3; no se aplicó actualización mayor o incompatible.

## NPM-DEV-002 — `tinypool` transitivo de Vitest
- Versión instalada `1.1.1`; npm audit reporta dos advisories críticos (GHSA-5gmw-xhrv-c9v3, GHSA-85c8-ppgw-ccpr) para `tinypool <=2.1.1`.
- Estado: pendiente. npm prescribe actualización mayor de Vitest a `5.1.2`; no se forzó por el riesgo de incompatibilidad y restricciones indicadas.
- Aplicabilidad: herramienta de pruebas, no incluida en el conjunto de dependencias de producción. Esto no equivale a afirmar riesgo cero en la cadena de desarrollo.

## Pentesting y pruebas manuales
- ZAP inicial: no ejecutado.
- ZAP posterior PR2: no ejecutado; herramienta no disponible dentro del tiempo y entorno de entrega. No existe comparación automatizada inicial/final.
- Prueba manual registrada en PR1: GET de salud y catálogos públicos devolvieron 200; POST de edificio sin sesión devolvió 401. Evidencia original intacta en `../PR1/manual-auth-001.md`.
- Pruebas manuales posteriores PR2: no ejecutadas. La regresión CSRF reportada aquí es automatizada, no manual.

## Evidencias fuente
- Reporte original npm PR1, no modificado: `../PR1/npm-audit-original.json`.
- Reportes npm PR2: `npm-audit.txt`, `npm-audit-prod.txt`, `npm-versions.txt`.
