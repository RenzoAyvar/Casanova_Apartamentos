# SPEC — PR1: Construcción de la aplicación y pentesting inicial

## Estado
Propuesta para revisión. No iniciar implementación, instalación de dependencias ni pruebas hasta aprobación del Harness por el propietario.

## Resultado
Aplicación CasaNova funcional en Windows local, con gestión completa de edificios y departamentos asociados, consulta pública, mapa y evidencia inicial reproducible de seguridad.

## Alcance funcional
- Frontend React + TypeScript + Vite.
- Backend FastAPI + SQLAlchemy + SQLite.
- Administrador gestiona edificios y departamentos mediante CRUD.
- Edificio: nombre, dirección, latitud y longitud. Validar campos requeridos y rangos geográficos.
- Departamento asociado a edificio: número, piso, área, dormitorios, baños, precio, descripción y estado. Validar campos, tipos y rangos razonables; definir en documentación qué estados se permiten y qué campos son obligatorios antes de codificar.
- Visitante consulta un catálogo público de edificios/departamentos y su información, sin permisos de modificación.
- Leaflet + OpenStreetMap muestra edificios georreferenciados con atribución visible. Sin geocodificación automática.
- Diferenciar capacidades de administrador y visitante y proteger operaciones de escritura conforme a un mecanismo de autorización documentado antes de implementar. No exponer credenciales de demostración ni secretos en el repositorio.
- Manejo claro de validaciones, errores y estados de interfaz.

## Pruebas y seguridad
- Pytest cubre API, validaciones, autorización, CRUD, relaciones y persistencia SQLite.
- Vitest cubre UI, catálogo, formularios/controles de acceso y mapa con red externa aislada.
- OWASP ZAP ejecutado contra la instancia local de prueba de CasaNova, con alcance/configuración y fecha registrados.
- Pruebas manuales de seguridad documentadas con pasos reproducibles, resultado esperado/observado y criterio asociado.
- Conservar evidencia original de hallazgos (reportes/capturas/logs) sin edición; generar copias sanitizadas para versionar si hay información sensible. Cada hallazgo recibe ID estable, severidad, URL/área, evidencia, pasos de reproducción y estado inicial.

## Fuera de alcance
Despliegue, pagos, geocodificación, rutas, analítica, importación/exportación, servicios externos de negocio y cualquier función no descrita arriba.

## Criterios de aceptación verificables
- [ ] PR1-A1: frontend y backend arrancan localmente en Windows con instrucciones reproducibles y SQLite; no usan tecnologías excluidas.
- [ ] PR1-A2: administrador puede crear, consultar, actualizar y eliminar edificios con nombre, dirección y coordenadas; Pytest verifica persistencia, validación y errores.
- [ ] PR1-A3: administrador puede crear, consultar, actualizar y eliminar departamentos asociados con todos los campos requeridos; Pytest verifica CRUD, relación y validación.
- [ ] PR1-A4: visitante puede consultar el catálogo y no puede ejecutar operaciones de modificación; pruebas automatizadas verifican lectura pública y denegación de escritura no autorizada.
- [ ] PR1-A5: mapa presenta edificios con coordenadas válidas, permite identificar ubicación y mantiene atribución de OpenStreetMap; Vitest verifica marcadores/estados sin red real.
- [ ] PR1-A6: Vitest y Pytest pasan; salidas y comandos exactos quedan registrados.
- [ ] PR1-A7: OWASP ZAP y pruebas manuales se ejecutan contra la instancia local autorizada; alcance, método, fecha y resultado quedan registrados.
- [ ] PR1-A8: cada vulnerabilidad inicial tiene ID y evidencia original preservada, además de registro sanitizado versionable cuando corresponda.
- [ ] PR1-A9: cada criterio y prueba se traza a un registro de ejecución y a evidencia asociada cuando corresponda.

## Verificación y evidencia
Usar los formatos de `harness/runs/README.md` y `harness/evidence/README.md`. No ejecutar escaneos contra sistemas externos. Registrar pruebas no ejecutadas como tales y su motivo. Si no se encuentran vulnerabilidades, conservar el reporte de ejecución y declarar explícitamente resultado sin hallazgos.

## Decisiones previas a implementación
Antes de codificar, documentar los valores permitidos de estado, obligatoriedad/rangos de cada campo no especificado, unicidad del número por edificio, política de borrado de edificios con departamentos y mecanismo local de autorización de administrador/visitante. No inventar autenticación o credenciales de producción.
