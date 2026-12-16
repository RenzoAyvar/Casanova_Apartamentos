# SPEC — PR2: Mapa y verificación final

## Estado
Propuesta para revisión. No implementar hasta aprobación explícita del Harness y de ambos SPEC.

## Resultado
La aplicación de PR1 presenta edificios georreferenciados en un mapa interactivo y alcanza criterios finales de calidad y seguridad documentados.

## Alcance
- Integrar Leaflet en la interfaz React y mostrar marcadores para edificios con coordenadas válidas.
- Usar teselas de OpenStreetMap con atribución visible. Documentar dependencia de conectividad para cargar teselas.
- Al seleccionar un marcador, mostrar nombre/dirección y enlace a la información del edificio; al seleccionar un edificio, centrar/enfocar el mapa en su ubicación.
- Estados de carga, error y ausencia de edificios; el resto de CRUD de PR1 sigue operativo.
- Pruebas frontend del mapa con dependencias externas aisladas y pruebas de backend que garanticen coordenadas válidas.
- Ejecutar OWASP ZAP contra la instancia local de prueba, con alcance explícito, y clasificar/remediar hallazgos pertinentes antes de cerrar.

## Fuera de alcance
Geocodificación automática, rutas, ubicación del usuario, proveedores pagos, mapas sin conexión, autenticación y despliegue.

## Criterios de aceptación verificables
- [ ] PR2-A1: mapa muestra un marcador por cada edificio cargado con coordenadas válidas.
- [ ] PR2-A2: marcador y selección de edificio permiten identificar y abrir la información del edificio correspondiente.
- [ ] PR2-A3: atribución de OpenStreetMap es visible y la interfaz maneja carga/error/resultado vacío.
- [ ] PR2-A4: Vitest verifica renderizado de marcadores, selección y estados del mapa sin depender de red real.
- [ ] PR2-A5: suite Pytest y Vitest completa pasa y su salida está registrada.
- [ ] PR2-A6: OWASP ZAP se ejecuta solo contra la instancia local autorizada; reporte sanitizado y alcance quedan registrados. Hallazgos altos/críticos quedan corregidos o PR2 no se acepta; cualquier excepción requiere decisión documentada del propietario.
- [ ] PR2-A7: instrucciones Windows permiten reproducir la ejecución local y las verificaciones sin tecnologías excluidas.
- [ ] PR2-A8: trazabilidad de todos los criterios y evidencias queda en registros del Harness.

## Verificación y evidencia
Registrar versión/configuración de ZAP, URL objetivo local, modo/perfil de escaneo, fecha, resumen y referencias al reporte sanitizado. No guardar tokens, datos personales ni información sensible. Ejecutar Pytest y Vitest y anotar cada resultado.
