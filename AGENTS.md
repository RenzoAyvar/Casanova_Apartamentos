# AGENTS.md — CasaNova

## Propósito y autoridad
CasaNova es una aplicación local para administrar edificios y departamentos y ofrecer un catálogo público de consulta. Sigue `harness/GOALS.md`, `harness/context/architecture.md`, `harness/PLANS.md` y el SPEC de la entrega activa. Hay exactamente dos Pull Requests: PR1 entrega la aplicación funcional y evidencia de seguridad inicial; PR2 mitiga vulnerabilidades confirmadas y verifica el resultado. No crees otros PR.

## Flujo Harness
1. Antes de trabajar en una entrega, revisa su SPEC, criterios y decisiones cerradas.
2. Trabaja solo en el alcance de la entrega activa. PR2 no incorpora funcionalidades de negocio.
3. Para cada criterio, ejecuta la validación indicada cuando corresponda y enlaza evidencia en registros de `harness/runs/` y `harness/evidence/`.
4. Registra comandos exactos, fecha, entorno, resultado, limitaciones y referencias. No declares éxito para validaciones no ejecutadas.
5. Ante ambigüedades relevantes, registra la pregunta y espera resolución antes de ampliar alcance.

## Restricciones técnicas
- Frontend: React + TypeScript + Vite; pruebas con Vitest.
- Backend: FastAPI + SQLAlchemy + SQLite; pruebas con Pytest.
- Mapa: Leaflet + OpenStreetMap.
- Entorno local Windows.
- No Docker, PostgreSQL, Alembic, AWS, microservicios, servicios pagos ni funcionalidades fuera del alcance aprobado.
- No instalar dependencias hasta que se apruebe el inicio de PR1.

## Seguridad y evidencia
- No introduzcas vulnerabilidades intencionalmente. Usa validación de entradas y manejo seguro de errores.
- PR1 incluye pruebas con OWASP ZAP y pruebas manuales autorizadas sobre CasaNova local; conserva evidencia original de hallazgos sin alterar y una copia/resumen sanitizado para el repositorio si contiene datos sensibles.
- PR2 trata los hallazgos registrados en PR1: confirma, corrige cuando proceda, vuelve a probar y compara resultados. Registra falsos positivos y riesgos pendientes con justificación.
- Nunca pruebes sistemas ajenos. No guardes secretos, credenciales ni datos personales reales en evidencias versionadas.

## Aceptación
Una entrega se acepta solo cuando cada criterio verificable de su SPEC tiene resultado y evidencia asociada cuando corresponda, y todas las pruebas requeridas están registradas. Las excepciones o riesgos pendientes deben quedar documentados y aprobados por el propietario.
