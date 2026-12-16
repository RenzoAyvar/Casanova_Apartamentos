# Arquitectura prevista

## Vista general
Aplicación web local Windows: frontend SPA React + TypeScript + Vite consume API JSON de FastAPI. FastAPI valida y autoriza solicitudes, aplica reglas del dominio y persiste mediante SQLAlchemy en SQLite. Leaflet renderiza edificios en OpenStreetMap. No hay microservicios.

## Componentes y datos
- **Frontend:** catálogo público, vistas/formularios administrativos y mapa. Cliente API tipado. Vitest para UI, catálogo, flujos de sesión y mapa.
- **Backend:** rutas FastAPI, esquemas, capa SQLAlchemy, modelos, autenticación y autorización.
- **Edificio:** nombre/dirección requeridos; latitud [-90, 90], longitud [-180, 180].
- **Departamento:** edificio existente, número único por edificio, piso entero >= 0, área decimal > 0, dormitorios/baños enteros >= 0, precio decimal > 0, descripción requerida y estado Disponible/Vendido.
- **Borrado:** edificio con departamentos responde HTTP 409 y conserva datos.
- **Persistencia:** SQLite local aloja datos de dominio y registros de sesión administrativa.

## Autenticación y ciclo de vida de sesión
Un único administrador local. El hash Argon2id llega por `ADMIN_PASSWORD_HASH`; no se persiste contraseña en texto plano ni se incluye hash real/secretos en repositorio. Si falta la variable, administración queda deshabilitada y catálogo disponible; formato inválido produce error genérico seguro. Sin credenciales predeterminadas. Operación documentará generación local del hash y configuración PowerShell sin valores funcionales.

Al autenticarse correctamente, backend genera un identificador de sesión nuevo con generador criptográficamente seguro y guarda el registro en SQLite. La cookie lleva el identificador opaco, `HttpOnly`, `SameSite=Strict` y `Secure` bajo HTTPS. La sesión expira absolutamente a los 30 minutos de creación; no existe renovación deslizante ni actividad que extienda ese plazo.

En cada operación protegida, FastAPI consulta el registro y verifica existencia, vencimiento y ausencia de revocación, además del permiso administrativo. Logout revoca el registro en SQLite y expira la cookie; solicitudes posteriores con ese identificador se rechazan. Los identificadores de sesión, cookies, tokens CSRF y secretos nunca aparecen en logs.

No almacenar tokens en localStorage/sessionStorage. Toda mutación requiere token CSRF no predecible vinculado a la sesión y validado por FastAPI; no admitir mutaciones GET. Las decisiones de autorización se ejecutan siempre en backend, no en la interfaz.

## Mapa y límites de confianza
Leaflet usa marcadores con coordenadas válidas y atribución visible. No se envían datos del catálogo a proveedor de mapas; solo se cargan teselas públicas de OpenStreetMap. Visitantes leen catálogo. CORS se limita al origen local; no exponer la instancia en redes públicas.

## Flujo de entregas
- PR1 construye el producto completo y ejecuta pruebas funcionales, OWASP ZAP y comprobaciones manuales iniciales; conserva inventario y evidencia original de hallazgos.
- PR2 revisa y mitiga hallazgos confirmados, repite seguridad, ejecuta regresión funcional y compara resultados. No añade funciones de negocio.

## Entorno y restricciones
Windows local, React/Vite, FastAPI/SQLAlchemy/SQLite, Leaflet/OpenStreetMap, Pytest y Vitest. Sin Docker, PostgreSQL, Alembic, AWS, microservicios ni servicios pagos. No instalar dependencias antes de aprobar PR1.
