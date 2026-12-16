# SPEC — PR1: Base funcional de gestión

## Estado
Propuesta para revisión. No implementar hasta aprobación explícita del Harness y de ambos SPEC.

## Resultado
Frontend/backend ejecutables localmente en Windows con gestión CRUD de edificios y departamentos asociados, persistidos en SQLite y cubiertos por pruebas automatizadas.

## Alcance
- Configuración mínima React + TypeScript + Vite y FastAPI + SQLAlchemy + SQLite.
- Edificio: identificador, nombre, dirección, latitud y longitud. Nombre y dirección requeridos; coordenadas requeridas y dentro de rangos geográficos válidos.
- Departamento: identificador, edificio asociado, número/identificador visible, piso opcional y estado/observación opcional solo si se confirma en diseño. Para mantener alcance mínimo, priorizar identificador visible requerido y piso opcional.
- Endpoints JSON documentados para listar/crear/consultar/actualizar/eliminar edificios y listar/crear/consultar/actualizar/eliminar departamentos dentro de un edificio.
- Validación de relaciones; respuesta 404 para recursos inexistentes, 422 para entradas inválidas y errores sin trazas internas.
- Interfaz para listar/consultar edificios y departamentos y realizar operaciones CRUD; mostrar errores de validación/API.
- Instrucciones de preparación y ejecución local en Windows.

## Fuera de alcance
Mapa (PR2), cuentas/autenticación, pagos, despliegue, importación/exportación, analítica y cualquier servicio remoto distinto a teselas del mapa.

## Criterios de aceptación verificables
- [ ] PR1-A1: backend arranca en Windows con SQLite local siguiendo instrucciones documentadas, sin Docker/AWS/PostgreSQL/Alembic.
- [ ] PR1-A2: Pytest verifica operaciones CRUD de edificios y departamentos, persistencia y asociación correcta.
- [ ] PR1-A3: Pytest verifica rechazo de coordenadas fuera de rango, campos requeridos inválidos y referencias inexistentes; errores no incluyen traceback.
- [ ] PR1-A4: frontend arranca con Vite y permite completar CRUD y ver los datos devueltos por la API.
- [ ] PR1-A5: Vitest cubre formularios/listados y presentación de errores principales.
- [ ] PR1-A6: documentación identifica comandos Windows, configuración local y contrato de API.
- [ ] PR1-A7: ejecución de pruebas y evidencias quedan registradas según `harness/runs/README.md` y `harness/evidence/README.md`.

## Verificación y evidencia
Pytest y Vitest; registrar comando exacto, versiones relevantes, resultado y fecha. Guardar salidas sanitizadas bajo `harness/evidence/`. No incluir ZAP en esta fase salvo decisión expresa; el análisis de seguridad integral es PR2.

## Decisiones que deben cerrarse antes de implementar
Confirmar unicidad del número de departamento por edificio y la política de eliminación de edificio con departamentos: se propone impedir eliminación y responder 409 hasta que los departamentos se eliminen, evitando borrados en cascada inesperados.
