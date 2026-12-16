# Plan de entregas

El proyecto tiene exactamente dos Pull Requests. No se separan las funcionalidades principales entre ellos.

## PR1 — Construcción de la aplicación y pentesting inicial
Entrega la aplicación funcional completa: frontend, backend, CRUD de edificios y departamentos, catálogo público, perfiles administrador/visitante, mapa, Pytest y Vitest. Ejecuta pruebas de penetración con OWASP ZAP y pruebas manuales autorizadas; registra y conserva las evidencias originales de las vulnerabilidades encontradas. Especificación: `harness/build/SPEC-PR1.md`.

## PR2 — Mitigación de vulnerabilidades y pruebas posteriores
Se limita a revisar los hallazgos documentados en PR1, corregir vulnerabilidades confirmadas, repetir pentesting, ejecutar pruebas funcionales de regresión, comparar resultados y documentar mitigaciones, falsos positivos y riesgos pendientes. No agrega funcionalidades de negocio. Especificación: `harness/build/SPEC-PR2.md`.
