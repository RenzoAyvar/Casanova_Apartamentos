# Arquitectura prevista

## Vista general
Aplicación web local con frontend SPA React + TypeScript + Vite y backend HTTP FastAPI. El frontend consume la API JSON del backend; el backend valida entradas, aplica reglas sencillas de dominio y usa SQLAlchemy para persistir en SQLite. El mapa se renderiza en el navegador con Leaflet y teselas de OpenStreetMap.

## Componentes
- **Frontend:** vistas para listado/detalle y formularios de edificios y departamentos; cliente HTTP tipado; componentes de mapa. Vitest para pruebas unitarias y de componentes.
- **Backend:** routers FastAPI, esquemas de entrada/salida, capa de acceso SQLAlchemy y modelos de edificios/departamentos. Pytest para API, persistencia y validaciones.
- **Datos:** SQLite local. Un edificio tiene nombre/dirección y coordenadas geográficas; sus departamentos se relacionan con el edificio. Definir campos obligatorios, tipos y reglas de unicidad en el SPEC antes de codificar.
- **Mapa:** marcadores derivados de coordenadas válidas almacenadas; atribución y configuración de teselas conforme a OpenStreetMap. No se envían datos de gestión a proveedores de mapas.

## Límites de confianza y operación
El navegador solo accede a la API local configurada. La API valida tipos, rangos y relaciones, no expone trazas internas ni secretos. SQLite y los archivos de desarrollo permanecen locales. CORS se limita al origen de desarrollo documentado. No incluir autenticación salvo que se apruebe como cambio de alcance; no exponer la instancia local a redes públicas.

## Entorno y verificación
Windows local, sin contenedores ni servicios administrados. Comandos reproducibles de instalación/ejecución se documentarán con las entregas. Backend: Pytest; frontend: Vitest. OWASP ZAP analiza únicamente la instancia local de prueba, con alcance y resultados registrados.

## Decisiones pendientes para SPEC
Los SPEC fijarán campos y reglas concretas, contratos/rutas API, estrategia de borrado de relaciones, límites de paginación si aplican, versiones compatibles y comandos Windows. Mantenerlos simples y dentro de objetivos.
