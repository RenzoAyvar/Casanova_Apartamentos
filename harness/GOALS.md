# Objetivos del proyecto CasaNova

## Propósito
Entregar una aplicación web local que permita administrar edificios y departamentos asociados, publicar un catálogo de consulta y visualizar las ubicaciones de los edificios en un mapa.

## Alcance funcional
- Edificios: nombre y dirección obligatorios; latitud [-90, 90]; longitud [-180, 180]. CRUD administrador; no eliminar con departamentos asociados.
- Departamentos: número requerido y único por edificio; piso entero >= 0; área decimal > 0; dormitorios/baños enteros >= 0; precio decimal > 0; descripción requerida; estado Disponible o Vendido; siempre asociados a edificio existente.
- Catálogo público para visitantes y mapa Leaflet + OpenStreetMap.
- Un único administrador autenticado mediante contraseña configurada como hash Argon2id en `ADMIN_PASSWORD_HASH`, con sesiones de cookie seguras y protección CSRF en modificaciones.

## Calidad y seguridad
- React + TypeScript + Vite, con pruebas Vitest.
- FastAPI + SQLAlchemy + SQLite, con pruebas Pytest.
- Operación reproducible local en Windows.
- PR1 entrega aplicación funcional, pruebas funcionales y evidencia inicial de pruebas OWASP ZAP y manuales.
- PR2 revisa hallazgos de PR1, mitiga vulnerabilidades confirmadas, repite pentesting, ejecuta regresión funcional y compara resultados.

## Límites
No Docker, PostgreSQL, Alembic, AWS, microservicios, servicios pagos, dependencias antes de aprobar PR1 ni funcionalidades innecesarias. Sin registro público, recuperación de contraseña ni múltiples administradores. PR2 no agrega funciones de negocio.

## Medición
Los criterios de PR1 y PR2 están en sus SPEC. Cada criterio se vincula a validación, registro de ejecución y evidencia cuando corresponda conforme a `harness/runs/README.md` y `harness/evidence/README.md`.
