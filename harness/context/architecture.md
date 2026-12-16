# Arquitectura prevista

## Vista general
Aplicación web local Windows: frontend SPA React + TypeScript + Vite consume API JSON de FastAPI. FastAPI valida y autoriza solicitudes, aplica reglas del dominio y persiste mediante SQLAlchemy en SQLite. Leaflet renderiza edificios en OpenStreetMap. No hay microservicios.

## Componentes y datos
- **Frontend:** catálogo de consulta pública, vistas/formularios de administración y mapa. Cliente API tipado. Vitest para UI, catálogo, permisos presentados y mapa.
- **Backend:** rutas FastAPI, esquemas de validación, capa SQLAlchemy y modelos.
- **Edificio:** nombre, dirección, latitud y longitud.
- **Departamento:** edificio relacionado, número, piso, área, dormitorios, baños, precio, descripción y estado.
- **Persistencia:** SQLite local. Reglas de obligatoriedad, rangos, estados, unicidad y eliminación se cierran en SPEC/decisiones antes de codificar.
- **Mapa:** marcadores basados en coordenadas válidas y atribución visible. No se envían datos del catálogo a un proveedor de mapas; solo se cargan teselas públicas de OpenStreetMap.

## Perfiles y límites de confianza
Visitantes consultan el catálogo; administradores pueden modificar edificios y departamentos. El backend es la autoridad para permisos, no solo la interfaz. El mecanismo local de autorización, configuración y manejo seguro de credenciales debe documentarse antes de implementación. CORS se limita al origen local requerido. Errores no revelan trazas ni secretos. No exponer la instancia local a redes públicas.

## Flujo de entregas
- PR1 construye el producto completo y ejecuta pruebas funcionales, OWASP ZAP y comprobaciones manuales iniciales; conserva inventario y evidencia original de hallazgos.
- PR2 revisa y mitiga hallazgos confirmados, repite seguridad, ejecuta regresión funcional y compara resultados. No añade funciones de negocio.

## Entorno y restricciones
Windows local, React/Vite, FastAPI/SQLAlchemy/SQLite, Leaflet/OpenStreetMap, Pytest y Vitest. Sin Docker, PostgreSQL, Alembic, AWS, microservicios ni servicios pagos. No instalar dependencias antes de aprobar PR1.
