# Objetivos del proyecto CasaNova

## Propósito
Entregar una aplicación web local que permita administrar edificios y departamentos asociados, publicar un catálogo de consulta y visualizar las ubicaciones de los edificios en un mapa.

## Alcance funcional
- Edificios: nombre y dirección obligatorios; latitud entre -90 y 90; longitud entre -180 y 180. Operaciones CRUD para el perfil administrador; no eliminar si hay departamentos asociados.
- Departamentos asociados a edificios: número obligatorio y único dentro del edificio, piso entero no negativo, área decimal mayor que cero, dormitorios y baños enteros no negativos, precio decimal mayor que cero, descripción obligatoria y estado Disponible o Vendido. Cada departamento pertenece a un edificio existente.
- Catálogo público para visitantes, con consulta de edificios/departamentos y mapa.
- Perfil único administrador para gestionar información y visitante para consultar.

## Calidad y seguridad
- React + TypeScript + Vite, con pruebas Vitest.
- FastAPI + SQLAlchemy + SQLite, con pruebas Pytest.
- Operación reproducible local en Windows.
- PR1 entrega aplicación funcional, pruebas funcionales y evidencia inicial de pruebas de penetración OWASP ZAP y manuales.
- PR2 revisa hallazgos de PR1, mitiga vulnerabilidades confirmadas, repite pentesting, ejecuta regresión funcional y compara resultados.

## Límites
No Docker, PostgreSQL, Alembic, AWS, microservicios, servicios pagos, dependencias antes de aprobar PR1 ni funcionalidades innecesarias. No registro público, recuperación de contraseñas ni múltiples administradores. PR2 no agrega funcionalidades de negocio.

## Medición
Los criterios de PR1 y PR2 están en sus SPEC. Cada criterio se vincula a validación, registro de ejecución y evidencia cuando corresponda conforme a `harness/runs/README.md` y `harness/evidence/README.md`.
