# AGENTS.md — CasaNova

## Alcance
CasaNova es una aplicación local para gestionar edificios y departamentos, consultar su información y visualizar ubicaciones geográficas. Respeta los objetivos en `harness/GOALS.md`, la arquitectura en `harness/context/architecture.md`, el plan en `harness/PLANS.md` y el SPEC de la entrega activa.

## Flujo de trabajo
- Antes de implementar, revisa el SPEC correspondiente y registra el alcance y criterios de aceptación.
- Trabaja únicamente en la entrega activa (PR1 o PR2); no mezcles alcance de entregas.
- No implementes funcionalidades no especificadas. Si hay ambigüedad o una decisión que altera el alcance, documenta la pregunta en el registro de ejecución y espera decisión.
- Mantén los cambios pequeños, tipados y revisables. Actualiza documentación de API y operación cuando cambie el comportamiento.
- No abras más de dos Pull Requests en todo el proyecto: PR1 y PR2 según `harness/PLANS.md`.

## Restricciones técnicas
- Frontend: React + TypeScript + Vite; pruebas con Vitest.
- Backend: FastAPI + SQLAlchemy + SQLite; pruebas con Pytest.
- Mapa: Leaflet con teselas de OpenStreetMap.
- Desarrollo y ejecución local en Windows.
- No usar Docker, AWS, PostgreSQL, Alembic ni servicios pagos.
- No instalar dependencias ajenas a los SPEC ni introducir secretos.
- No crear vulnerabilidades intencionalmente. Validar entradas y errores de forma segura.

## Calidad y seguridad
- Cada fase debe satisfacer todos sus criterios verificables antes de considerarse completa.
- Ejecuta las pruebas indicadas por el SPEC y anota comandos, fecha, resultado y limitaciones en `harness/runs/`.
- Registra evidencia verificable (salida de pruebas, capturas o reportes sanitizados) bajo `harness/evidence/`, referenciada desde el registro. No guardar credenciales, datos personales reales ni secretos.
- La validación ZAP es una prueba de seguridad autorizada contra la instancia local de CasaNova; registra configuración, alcance y hallazgos. No pruebes sistemas externos.
- No declares éxito si una prueba no se ejecutó; marca explícitamente `no ejecutada` y su motivo.

## Registros
Usa `harness/runs/README.md` para el formato de cada ejecución y `harness/evidence/README.md` para el inventario de evidencia. Conserva registros legibles y vinculados a la entrega/criterio correspondiente.
