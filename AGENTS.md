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
- Hay un único administrador. La aplicación recibe el hash Argon2id de su contraseña por `ADMIN_PASSWORD_HASH`; nunca guardar ni versionar contraseña original, hash real o secretos. No usar credenciales predeterminadas. Documentar generación local segura del hash y configuración de la variable en PowerShell sin incluir valores funcionales en el repositorio.
- La autenticación usa sesiones mediante cookies `HttpOnly`, `SameSite=Strict` para la aplicación local y `Secure` cuando se use HTTPS. La sesión tiene expiración absoluta de 30 minutos y se invalida al cerrar sesión. No almacenar tokens de autenticación en `localStorage` ni `sessionStorage`.
- Toda operación que modifica información requiere sesión administrativa y protección CSRF validada por FastAPI. El backend comprueba sesión y autorización en cada operación protegida; ocultar controles React no es seguridad.
- Si `ADMIN_PASSWORD_HASH` no está configurada, el acceso administrativo permanece deshabilitado; el catálogo público sigue disponible. Hash malformado produce error de configuración seguro, sin revelar valores sensibles.
- Nunca mostrar contraseñas, hashes, cookies, identificadores de sesión ni secretos en logs o respuestas HTTP.
- No implementar registro público, recuperación de contraseñas ni múltiples administradores.
- No introduzcas vulnerabilidades intencionalmente. PR1 incluye pruebas ZAP y manuales autorizadas solo contra CasaNova local; preserva evidencia original y sanitiza copias versionables. PR2 revisa y mitiga hallazgos de PR1, repite validaciones y compara resultados.
- No pruebes sistemas ajenos. No guardes secretos, credenciales ni datos personales reales en evidencias versionadas.

## Aceptación
Una entrega se acepta solo cuando cada criterio verificable de su SPEC tiene resultado y evidencia asociada cuando corresponda, y todas las pruebas requeridas están registradas. Las excepciones o riesgos pendientes deben quedar documentados y aprobados por el propietario.
