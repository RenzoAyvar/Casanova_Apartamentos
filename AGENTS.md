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
- Hay un único administrador. La aplicación recibe el hash Argon2id por `ADMIN_PASSWORD_HASH`; nunca guardar ni versionar contraseña original, hash real o secretos. No usar credenciales predeterminadas.
- Las sesiones administrativas se persisten del lado servidor en SQLite. Cada identificador se genera con generador criptográficamente seguro; login exitoso crea un identificador nuevo. La cookie es `HttpOnly`, `SameSite=Strict` local y `Secure` bajo HTTPS. Sesión de expiración absoluta de 30 minutos, sin renovación automática que la prolongue indefinidamente.
- FastAPI comprueba existencia, vigencia y revocación de la sesión en cada operación protegida. Logout revoca la sesión en SQLite y expira la cookie. Mutaciones requieren token CSRF vinculado a la sesión y validado por FastAPI. No guardar tokens en `localStorage`/`sessionStorage`.
- Si `ADMIN_PASSWORD_HASH` falta o es inválida, no permitir acceso administrativo; el catálogo público permanece disponible. No exponer contraseñas, hashes, IDs de sesión, cookies, tokens CSRF ni secretos en logs o respuestas.
- Documentar generación local del hash y configuración de variable en PowerShell sin valores funcionales, credenciales ni secretos en repositorio.
- No implementar registro público, recuperación de contraseñas ni múltiples administradores.
- No introduzcas vulnerabilidades intencionalmente. PR1 incluye pruebas ZAP y manuales autorizadas solo contra CasaNova local; preserva evidencia original y sanitiza copias versionables. PR2 revisa y mitiga hallazgos de PR1, repite validaciones y compara resultados.
- No pruebes sistemas ajenos. No guardes secretos, credenciales ni datos personales reales en evidencias versionadas.

## Aceptación
Una entrega se acepta solo cuando cada criterio verificable de su SPEC tiene resultado y evidencia asociada cuando corresponda, y todas las pruebas requeridas están registradas. Las excepciones o riesgos pendientes deben quedar documentados y aprobados por el propietario.
