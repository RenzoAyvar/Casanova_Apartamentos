# Auditoría inicial de dependencias

- Evidencia original: `npm-audit-original.json`.
- Alcance completo: 3 advisories en dependencias de desarrollo (1 moderada, 2 críticas), asociadas a Vitest y dependencias transitivas.
- Alcance de producción (`npm audit --omit=dev`): 0 vulnerabilidades reportadas.
- Estado: hallazgos de herramientas de desarrollo capturados para evaluación posterior; no se afirma que sean explotables en runtime de producción.
