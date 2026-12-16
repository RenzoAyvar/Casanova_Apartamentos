# Registro de ejecuciones

Crear un archivo por ejecución, por ejemplo `PR1-2026-12-15-001.md`; usar fecha real y secuencia única. No sobrescribir registros. Para comparaciones, crear registros separados y enlazarlos.

## Plantilla
- ID de ejecución:
- Entrega y criterios cubiertos:
- Tipo: Pytest / Vitest / OWASP ZAP / manual / otro:
- Fecha y hora local:
- Entorno y versiones:
- Objetivo y alcance autorizado (obligatorio para seguridad):
- Comando o pasos exactos:
- Resultado: pasó / falló / hallazgos / no ejecutada:
- Resumen de resultado y salida relevante:
- Hallazgos relacionados (IDs):
- Limitaciones/incidencias:
- Evidencias y ubicación original controlada:
- Evidencia sanitizada versionada:
- Ejecución inicial/posterior relacionada (si aplica):
- Responsable/revisión:

## Reglas
- Registrar cada suite y cada ejecución de pentesting por separado; indicar motivo si no se ejecuta.
- En pruebas manuales, anotar pasos reproducibles, resultado esperado y observado.
- Para PR2, vincular con las ejecuciones iniciales de PR1 y conservar la configuración comparable.
- No guardar credenciales, secretos ni datos personales reales en el repositorio.
