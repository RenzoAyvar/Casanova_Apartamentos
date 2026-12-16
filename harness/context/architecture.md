# Arquitectura prevista

## Vista general
Aplicación web local Windows: frontend SPA React + TypeScript + Vite consume API JSON de FastAPI. FastAPI valida y autoriza solicitudes, aplica reglas del dominio y persiste mediante SQLAlchemy en SQLite. Leaflet renderiza edificios en OpenStreetMap. No hay microservicios.

## Componentes y datos
- **Frontend:** catálogo de consulta pública, vistas/formularios de administración y mapa. Cliente API tipado. Vitest para UI, catálogo, permisos presentados y mapa.
- **Backend:** rutas FastAPI, esquemas de validación, capa SQLAlchemy y modelos.
- **Edificio:** nombre y dirección obligatorios; latitud [-90, 90], longitud [-180, 180]. No se aceptan coordenadas inválidas.
- **Departamento:** referencia a edificio existente; número requerido y único en el edificio; piso entero >= 0; área decimal > 0; dormitorios/baños enteros >= 0; precio decimal > 0; descripción requerida; estado `Disponible` o `Vendido`.
- **Borrado:** edificio con departamentos asociados no se elimina; API responde HTTP 409 Conflict con mensaje comprensible y conserva los datos.
- **Persistencia:** SQLite local. FastAPI valida reglas antes de persistir y maneja la integridad de relaciones.
- **Mapa:** marcadores basados en coordenadas válidas y atribución visible. No se envían datos del catálogo a un proveedor de mapas; solo se cargan teselas públicas de OpenStreetMap.

## Perfiles y límites de confianza
Visitantes consultan catálogo libremente. Hay un único administrador local; su contraseña se configura mediante variable(s) de entorno y se verifica con hash seguro, nunca se persiste en texto plano. El procedimiento Windows documentará cómo establecer la variable localmente sin incluir valor real ni secretos en el repositorio. No hay registro público, recuperación de contraseña ni múltiples administradores.

FastAPI es la autoridad de permisos: cada creación, actualización y eliminación exige autorización de administrador. Ocultar botones en React no es control de acceso. Errores no revelan trazas ni secretos. CORS se limita al origen local requerido. No exponer la instancia local a redes públicas.

## Flujo de entregas
- PR1 construye el producto completo y ejecuta pruebas funcionales, OWASP ZAP y comprobaciones manuales iniciales; conserva inventario y evidencia original de hallazgos.
- PR2 revisa y mitiga hallazgos confirmados, repite seguridad, ejecuta regresión funcional y compara resultados. No añade funciones de negocio.

## Entorno y restricciones
Windows local, React/Vite, FastAPI/SQLAlchemy/SQLite, Leaflet/OpenStreetMap, Pytest y Vitest. Sin Docker, PostgreSQL, Alembic, AWS, microservicios ni servicios pagos. No instalar dependencias antes de aprobar PR1.
