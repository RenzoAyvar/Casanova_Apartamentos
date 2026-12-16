# Objetivos del proyecto CasaNova

## Propósito
Entregar una aplicación web local que permita administrar edificios y departamentos asociados, publicar un catálogo de consulta y visualizar las ubicaciones de los edificios en un mapa.

## Alcance funcional
- Edificios: nombre, dirección, latitud y longitud; operaciones CRUD para el perfil administrador.
- Departamentos asociados a edificios: número, piso, área, dormitorios, baños, precio, descripción y estado; operaciones CRUD para el perfil administrador.
- Catálogo público para visitantes, con consulta de edificios y departamentos disponibles y su información pertinente.
- Mapa Leaflet + OpenStreetMap para visualizar edificios georreferenciados.
- Perfil administrador para gestionar información y perfil visitante para consultar.

## Calidad y seguridad
- React + TypeScript + Vite, con pruebas Vitest.
- FastAPI + SQLAlchemy + SQLite, con pruebas Pytest.
- Operación reproducible local en Windows.
- PR1 entrega aplicación funcional, pruebas funcionales y evidencia inicial de pruebas de penetración OWASP ZAP y manuales.
- PR2 revisa hallazgos de PR1, mitiga vulnerabilidades confirmadas, repite pentesting, ejecuta regresión funcional y compara resultados.

## Límites
No Docker, PostgreSQL, Alembic, AWS, microservicios, servicios pagos, dependencias antes de aprobar PR1 ni funcionalidades innecesarias. PR2 no agrega funcionalidades de negocio.

## Medición
Los criterios de PR1 y PR2 están en sus SPEC. Cada criterio se vincula a validación, registro de ejecución y evidencia cuando corresponda conforme a `harness/runs/README.md` y `harness/evidence/README.md`.
