# SPEC — PR1: Construcción de la aplicación y pentesting inicial

## Estado
Propuesta para revisión. No iniciar implementación, instalación de dependencias, pruebas ni pentesting hasta aprobación del Harness por el propietario.

## Resultado
Aplicación CasaNova funcional en Windows local, con gestión completa de edificios y departamentos asociados, consulta pública, mapa y evidencia inicial reproducible de seguridad.

## Alcance funcional
- Frontend React + TypeScript + Vite.
- Backend FastAPI + SQLAlchemy + SQLite.
- Administrador gestiona edificios y departamentos mediante CRUD; solo existe un administrador.
- Edificio: nombre y dirección obligatorios; latitud numérica en [-90, 90], longitud numérica en [-180, 180]. Rechazar coordenadas inválidas en creación y actualización.
- Departamento asociado a edificio: número obligatorio y único dentro del edificio; piso entero no negativo; área decimal > 0; dormitorios y baños enteros no negativos; precio decimal > 0; descripción obligatoria; estado exactamente `Disponible` o `Vendido`. Rechazar datos inválidos en creación y actualización. Cada departamento refiere a edificio existente.
- No eliminar edificio con departamentos: FastAPI responde HTTP 409 Conflict con mensaje comprensible y conserva datos.
- Visitante consulta libremente el catálogo público sin permiso de modificación.
- Leaflet + OpenStreetMap muestra edificios georreferenciados con atribución visible. Sin geocodificación automática.

## Autenticación, sesiones y autorización
- Existe un único perfil administrador. No hay registro público, recuperación de contraseñas ni administración de múltiples usuarios.
- La aplicación recibe el hash de contraseña mediante `ADMIN_PASSWORD_HASH`. El algoritmo es Argon2id. Nunca almacenar/versionar la contraseña original ni incluir un hash real, contraseña, secreto o credencial en archivos del repositorio. No usar contraseñas predeterminadas ni valores de ejemplo funcionales.
- Documentar generación local del hash con una herramienta aprobada al implementar y configuración de `ADMIN_PASSWORD_HASH` en PowerShell. No instalar herramientas ahora. Ejemplo documental debe usar marcador claramente ficticio y no pegable/funcional; indicar que el valor real se define localmente fuera del control de versiones y no se registra en historial o logs.
- Si la variable no está configurada, denegar todo acceso administrativo sin impedir la consulta pública. Si el hash tiene formato inválido, fallar de forma segura con error de configuración genérico; no degradar a autenticación permisiva ni usar credenciales por defecto.
- Las sesiones administrativas se almacenan del lado servidor en SQLite. El identificador de sesión se genera con un generador criptográficamente seguro; cada login correcto rota/genera un identificador nuevo, sin reutilizar el previo. El identificador opaco se entrega solo mediante cookie `HttpOnly`. Configurar `SameSite=Strict` para la aplicación local y `Secure` cuando se ejecute mediante HTTPS (en HTTP local de desarrollo no exigirlo).
- Cada sesión tiene expiración absoluta de 30 minutos desde su creación. No hay renovación automática ni deslizante que permita prolongarla indefinidamente; las solicitudes protegidas no amplían ese límite. Al vencer, se rechaza.
- En cada operación protegida FastAPI consulta el registro de sesión y comprueba que existe, no está revocado y sigue vigente, además de comprobar el permiso administrativo. No basta con validar la cookie en cliente.
- Cerrar sesión revoca en SQLite el registro vigente y expira la cookie en la respuesta. El identificador revocado no vuelve a autorizar solicitudes.
- No guardar tokens de autenticación en `localStorage` ni `sessionStorage`. Nunca incluir contraseñas, hashes, cookies, identificadores de sesión o secretos en logs o respuestas HTTP.
- Toda creación, actualización y eliminación de edificios/departamentos exige sesión administrativa. FastAPI valida sesión y permiso en cada solicitud protegida; ocultar botones React no es control de seguridad.
- Todas las operaciones que modifican datos requieren protección CSRF: token no predecible ligado a la sesión correspondiente, validado por backend en cada mutación. Rechazar token ausente/incorrecto, sesión/origen inválido. No aceptar mutaciones mediante GET. Documentar transporte sin exponer token en URL ni logs.
- Visitantes pueden consultar catálogo sin autenticarse.

## Pruebas y seguridad
- Pytest cubre API, reglas de validación, login, configuración, autorización, CSRF, CRUD, relaciones, conflicto 409 y persistencia SQLite.
- Vitest cubre UI, catálogo, formularios, manejo de sesión/errores y mapa con red externa aislada.
- OWASP ZAP contra instancia local de prueba y pruebas manuales autorizadas, con alcance/configuración/fecha registrados.
- Conservar evidencia original de hallazgos sin editar; generar copias sanitizadas para versionar si hay información sensible. Hallazgo con ID estable, severidad, área/URL, pasos, evidencia y estado inicial.

## Fuera de alcance
Despliegue, pagos, geocodificación, rutas, analítica, importación/exportación, registro público, recuperación de contraseña, múltiples administradores y funciones no descritas.

## Criterios de aceptación verificables
- [ ] PR1-A1: frontend y backend arrancan localmente en Windows con instrucciones reproducibles y SQLite, sin tecnologías excluidas.
- [ ] PR1-A2: CRUD de edificios autenticado; Pytest verifica campos, persistencia, límites inclusivos y rechazo de coordenadas fuera de rango.
- [ ] PR1-A3: CRUD de departamentos autenticado; Pytest verifica todos los campos, reglas, unicidad por edificio, edificio existente y persistencia.
- [ ] PR1-A4: eliminar edificio con departamentos devuelve HTTP 409 y mensaje comprensible sin alterar datos; Pytest verifica respuesta y persistencia.
- [ ] PR1-A5: visitante consulta catálogo sin autenticarse; solicitudes de escritura sin sesión válida son rechazadas por FastAPI.
- [ ] PR1-A6: Argon2id verifica contraseña desde `ADMIN_PASSWORD_HASH`; no se almacena contraseña en texto plano ni hay secretos/credenciales predeterminadas en repositorio. Documentación explica generación y configuración local PowerShell sin valor funcional.
- [ ] PR1-A7: con variable ausente, acceso administrativo se deniega y catálogo sigue disponible; con hash malformado se informa error genérico de configuración sin exponer secreto. Pytest verifica ambos casos.
- [ ] PR1-A8: cookie de sesión es HttpOnly, SameSite=Strict, Secure bajo HTTPS y expira a los 30 minutos; Pytest verifica atributos/configuración de respuesta.
- [ ] PR1-A9: cierre de sesión invalida sesión en servidor y cookie; solicitudes posteriores protegidas se rechazan. Pytest verifica flujo completo.
- [ ] PR1-A10: cada login correcto genera un identificador de sesión criptográficamente aleatorio nuevo; Pytest verifica que no reutiliza el identificador anterior.
- [ ] PR1-A11: la sesión se almacena en SQLite del lado servidor; Pytest verifica creación y lectura del registro mediante la cookie.
- [ ] PR1-A12: cookie y servidor aplican expiración absoluta a los 30 minutos, sin renovación automática por actividad; Pytest verifica caducidad y que solicitudes no extienden el vencimiento.
- [ ] PR1-A13: cada operación protegida valida en servidor existencia, vigencia y estado no revocado de la sesión; Pytest verifica sesión desconocida, caducada y revocada rechazadas.
- [ ] PR1-A14: logout marca la sesión revocada en SQLite y expira la cookie; Pytest verifica que la sesión ya no autoriza solicitudes.
- [ ] PR1-A15: todas las mutaciones requieren token CSRF vinculado a sesión válida; Pytest verifica rechazo ausente/incorrecto, aceptación válido, y rechazo de token perteneciente a otra sesión. Mutaciones por GET no existen.
- [ ] PR1-A16: tokens no se almacenan en localStorage/sessionStorage; revisión de código y prueba de cliente verifican la ausencia.
- [ ] PR1-A17: logs y respuestas de error no revelan contraseñas, hashes, cookies, sesiones ni secretos; pruebas/revisión con entradas centinela lo verifican.
- [ ] PR1-A18: mapa muestra edificios válidos y atribución; Vitest verifica marcadores/estados sin red real.
- [ ] PR1-A19: suites Pytest y Vitest pasan y resultados/comandos exactos quedan registrados.
- [ ] PR1-A20: ZAP y pruebas manuales se realizan solo contra instancia local autorizada; alcance, método, fecha y resultado se registran.
- [ ] PR1-A21: hallazgos iniciales tienen ID y evidencia original preservada con copia sanitizada cuando corresponda.
- [ ] PR1-A22: criterios y pruebas se trazan a registro de ejecución y evidencia asociada cuando corresponda.

## Verificación y evidencia
Usar formatos de `harness/runs/README.md` y `harness/evidence/README.md`. No probar sistemas externos. Registrar validaciones no ejecutadas y motivo. Si no hay hallazgos, conservar reporte y declarar resultado explícito sin hallazgos.

## Decisiones cerradas
Quedan fijadas reglas de dominio, Argon2id y variable `ADMIN_PASSWORD_HASH`; almacenamiento de sesiones en SQLite; identificador aleatorio seguro nuevo por login; validación en cada operación; expiración absoluta no deslizante de 30 minutos; revocación en logout; cookie y atributos; CSRF vinculado a sesión; autorización backend y comportamiento ante configuración inválida. Los nombres de endpoints y detalles de implementación se concretan sin debilitar estas decisiones y sin ampliar alcance.


