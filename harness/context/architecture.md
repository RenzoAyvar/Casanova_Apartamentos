# Arquitectura prevista

## Vista general
Aplicación web local Windows: frontend SPA React + TypeScript + Vite consume API JSON de FastAPI. FastAPI valida y autoriza solicitudes, aplica reglas del dominio y persiste mediante SQLAlchemy en SQLite. Leaflet renderiza edificios en OpenStreetMap. No hay microservicios.

## Componentes y datos
- **Frontend:** catálogo de consulta pública, vistas/formularios administrativos y mapa. Cliente API tipado. Vitest para UI, catálogo, flujos de sesión y mapa.
- **Backend:** rutas FastAPI, esquemas de validación, capa SQLAlchemy, modelos, autenticación y autorización.
- **Edificio:** nombre/dirección requeridos; latitud [-90, 90], longitud [-180, 180].
- **Departamento:** edificio existente, número único por edificio, piso entero >= 0, área decimal > 0, dormitorios/baños enteros >= 0, precio decimal > 0, descripción requerida y estado Disponible/Vendido.
- **Borrado:** edificio con departamentos responde HTTP 409 y conserva datos.
- **Persistencia:** SQLite local.

## Autenticación y sesiones
Un único administrador local. El hash Argon2id se suministra en `ADMIN_PASSWORD_HASH`; nunca se persiste contraseña en texto plano ni se incluye secreto/hash real en el repositorio. Si falta la variable, administración queda deshabilitada y el catálogo público sigue disponible. Si el formato del hash es inválido, se informa un error de configuración genérico y seguro. Sin credenciales predeterminadas.

Sesión autenticada mediante cookie `HttpOnly`, `SameSite=Strict`, `Secure` cuando se usa HTTPS y expiración absoluta de 30 minutos. Logout invalida sesión del lado servidor y expira cookie. No almacenar tokens en localStorage/sessionStorage. FastAPI comprueba sesión y permiso administrativo en cada mutación. Toda mutación requiere token CSRF ligado a sesión y validado por backend; no se admiten mutaciones GET. Los secretos, contraseñas, hashes, cookies y sesiones no aparecen en logs ni respuestas.

La documentación de operación explica generación local del hash y configuración en PowerShell sin proporcionar valores funcionales. La decisión de herramienta concreta para generar Argon2id se toma al implementar, sin instalar dependencias antes de aprobación.

## Mapa y límites de confianza
Leaflet usa marcadores con coordenadas válidas y atribución visible. No se envían datos del catálogo a proveedor de mapas; solo se cargan teselas públicas de OpenStreetMap. Visitantes leen catálogo. CORS se limita al origen local; no exponer la instancia en redes públicas.

## Flujo de entregas
- PR1 construye el producto completo y ejecuta pruebas funcionales, OWASP ZAP y comprobaciones manuales iniciales; conserva inventario y evidencia original de hallazgos.
- PR2 revisa y mitiga hallazgos confirmados, repite seguridad, ejecuta regresión funcional y compara resultados. No añade funciones de negocio.

## Entorno y restricciones
Windows local, React/Vite, FastAPI/SQLAlchemy/SQLite, Leaflet/OpenStreetMap, Pytest y Vitest. Sin Docker, PostgreSQL, Alembic, AWS, microservicios ni servicios pagos. No instalar dependencias antes de aprobar PR1.
