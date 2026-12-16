# SPEC — PR1: Construcción de la aplicación y pentesting inicial

## Estado
Propuesta para revisión. No iniciar implementación, instalación de dependencias ni pruebas hasta aprobación del Harness por el propietario.

## Resultado
Aplicación CasaNova funcional en Windows local, con gestión completa de edificios y departamentos asociados, consulta pública, mapa y evidencia inicial reproducible de seguridad.

## Alcance funcional
- Frontend React + TypeScript + Vite.
- Backend FastAPI + SQLAlchemy + SQLite.
- Administrador gestiona edificios y departamentos mediante CRUD; solo existe un perfil administrador.
- Edificio: nombre y dirección obligatorios; latitud numérica en [-90, 90] y longitud numérica en [-180, 180]. Rechazar coordenadas inválidas tanto al crear como al actualizar.
- Departamento asociado a edificio: número obligatorio y único dentro del edificio; piso entero no negativo; área decimal > 0; dormitorios y baños enteros no negativos; precio decimal > 0; descripción obligatoria; estado exactamente `Disponible` o `Vendido`. Rechazar datos inválidos al crear o actualizar. El departamento siempre referencia un edificio existente.
- Eliminar edificio con uno o más departamentos asociados está prohibido: FastAPI responde HTTP 409 Conflict con mensaje comprensible y no altera datos.
- Visitante consulta libremente el catálogo público de edificios/departamentos sin permisos de modificación.
- Leaflet + OpenStreetMap muestra edificios georreferenciados con atribución visible. Sin geocodificación automática.
- Autenticación local sencilla para un único administrador: contraseña configurada en variable(s) de entorno, nunca guardada en texto plano; verificación mediante hash seguro. Documentar el nombre de la variable y pasos para definir un valor localmente (por ejemplo, en la sesión de PowerShell o entorno local ignorado por Git); usar solo marcadores ficticios en ejemplos y nunca incluir credenciales, hashes, tokens o secretos en el repositorio.
- Las operaciones de creación, actualización y eliminación de edificios y departamentos requieren autorización. FastAPI verifica permisos en cada operación de escritura. Ocultar botones en React solo mejora la interfaz y no constituye control de seguridad.
- No implementar registro público, recuperación de contraseñas ni gestión de múltiples administradores.
- Manejo claro de validaciones, errores y estados de interfaz.

## Pruebas y seguridad
- Pytest cubre API, validaciones exactas de campos y límites, autenticación/autorización, CRUD, relaciones, conflicto HTTP 409 y persistencia SQLite.
- Vitest cubre UI, catálogo, formularios/controles de acceso y mapa con red externa aislada.
- OWASP ZAP ejecutado contra la instancia local de prueba de CasaNova, con alcance/configuración y fecha registrados.
- Pruebas manuales de seguridad documentadas con pasos reproducibles, resultado esperado/observado y criterio asociado.
- Conservar evidencia original de hallazgos (reportes/capturas/logs) sin edición; generar copias sanitizadas para versionar si hay información sensible. Cada hallazgo recibe ID estable, severidad, URL/área, evidencia, pasos de reproducción y estado inicial.

## Fuera de alcance
Despliegue, pagos, geocodificación, rutas, analítica, importación/exportación, servicios externos de negocio, registro público, recuperación de contraseña, múltiples administradores y cualquier función no descrita arriba.

## Criterios de aceptación verificables
- [ ] PR1-A1: frontend y backend arrancan localmente en Windows con instrucciones reproducibles y SQLite; no usan tecnologías excluidas.
- [ ] PR1-A2: administrador autenticado puede crear, consultar, actualizar y eliminar edificios; Pytest verifica campos obligatorios, persistencia, límites inclusivos de coordenadas y rechazo fuera de rango.
- [ ] PR1-A3: administrador autenticado puede hacer CRUD de departamentos con todos los campos y reglas especificados; Pytest verifica unicidad por edificio, rangos/tipos, edificio existente y persistencia.
- [ ] PR1-A4: intento de eliminar edificio con departamentos devuelve HTTP 409 y mensaje comprensible, sin eliminar edificio ni departamentos; Pytest verifica respuesta y estado de datos.
- [ ] PR1-A5: visitante consulta catálogo sin iniciar sesión y no puede modificar; Pytest verifica que FastAPI rechaza escrituras no autorizadas. El control se aplica en backend.
- [ ] PR1-A6: hay un único administrador configurado localmente por variable de entorno; contraseña no se almacena en texto plano y se verifica con hash seguro. La documentación no contiene credenciales ni secretos. Pytest verifica login correcto/incorrecto y permisos.
- [ ] PR1-A7: mapa presenta edificios con coordenadas válidas, permite identificar ubicación y mantiene atribución de OpenStreetMap; Vitest verifica marcadores/estados sin red real.
- [ ] PR1-A8: Vitest y Pytest pasan; salidas y comandos exactos quedan registrados.
- [ ] PR1-A9: OWASP ZAP y pruebas manuales se ejecutan contra la instancia local autorizada; alcance, método, fecha y resultado quedan registrados.
- [ ] PR1-A10: cada vulnerabilidad inicial tiene ID y evidencia original preservada, además de registro sanitizado versionable cuando corresponda.
- [ ] PR1-A11: cada criterio y prueba se traza a un registro de ejecución y a evidencia asociada cuando corresponda.

## Verificación y evidencia
Usar los formatos de `harness/runs/README.md` y `harness/evidence/README.md`. No ejecutar escaneos contra sistemas externos. Registrar pruebas no ejecutadas como tales y su motivo. Si no se encuentran vulnerabilidades, conservar el reporte de ejecución y declarar explícitamente resultado sin hallazgos.

## Decisiones cerradas
Los campos, reglas de validación, estados, unicidad, política de borrado y perfiles quedan definidos arriba. El único administrador local se configura mediante variable(s) de entorno, con contraseña verificada por hash seguro. La implementación debe seleccionar mecanismo/hash de forma segura y documentarlo sin publicar secretos; no añadir sistema de usuarios.
