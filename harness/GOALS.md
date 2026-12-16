# Objetivos del proyecto CasaNova

## Propósito
Desarrollar una aplicación web local que permita administrar edificios y sus departamentos, consultar sus datos y visualizar geográficamente los edificios.

## Objetivos funcionales
1. Permitir crear, consultar, actualizar y eliminar edificios.
2. Permitir gestionar departamentos asociados a un edificio y consultar sus datos.
3. Mostrar edificios en un mapa mediante Leaflet y OpenStreetMap a partir de coordenadas guardadas.
4. Mantener coherencia entre los datos mostrados y persistidos.

## Objetivos de calidad
- Interfaz React + TypeScript construida con Vite y verificable con Vitest.
- API FastAPI con SQLAlchemy y persistencia SQLite; verificable con Pytest.
- Validación de datos, manejo claro de errores y controles básicos de seguridad.
- Operación reproducible en Windows de forma local.
- Evidencia rastreable de pruebas funcionales, de integración y seguridad, incluida la ejecución autorizada de OWASP ZAP.

## Límites
No incluir Docker, AWS, PostgreSQL, Alembic, servicios pagos ni funcionalidades fuera de la gestión de edificios/departamentos, consulta de información y mapa. No implementar todavía hasta aprobar la estructura del Harness y ambos SPEC.

## Medición
Cada requisito se vincula a criterios de aceptación en `harness/build/SPEC-PR1.md` o `SPEC-PR2.md`. El estado se registra por criterio en `harness/runs/` y se respalda con referencias a evidencia en `harness/evidence/`.
