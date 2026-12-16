# SPEC — PR2: Mitigación de vulnerabilidades y pruebas posteriores

## Estado
Propuesta para revisión. Se ejecuta únicamente después de PR1 y de contar con su inventario y evidencias iniciales de seguridad.

## Resultado
Vulnerabilidades confirmadas de PR1 mitigadas y verificadas, con comparación trazable de pruebas iniciales y posteriores. La aplicación conserva las funcionalidades entregadas en PR1.

## Alcance exclusivo
- Revisar cada hallazgo identificado en PR1 y confirmar reproducibilidad, impacto y clasificación.
- Corregir vulnerabilidades confirmadas, priorizadas por severidad y riesgo.
- Repetir OWASP ZAP con alcance/configuración comparable sobre la instancia local.
- Repetir pruebas manuales pertinentes a los hallazgos.
- Ejecutar Pytest y Vitest como regresión funcional y añadir o ajustar pruebas de regresión de seguridad necesarias.
- Comparar resultados iniciales/finales por ID: estado, severidad, evidencia y explicación.
- Documentar mitigaciones, falsos positivos con justificación y riesgos pendientes con impacto/decisión.

## Fuera de alcance
Nuevas funcionalidades de negocio, cambios de diseño no necesarios para mitigar hallazgos, ampliación del catálogo/mapa, nuevas integraciones y refactorizaciones ajenas a los riesgos documentados.

## Criterios de aceptación verificables
- [ ] PR2-A1: todos los hallazgos de PR1 tienen revisión documentada, clasificación confirmada/no confirmada y evidencia asociada.
- [ ] PR2-A2: cada vulnerabilidad confirmada corregida tiene cambio vinculado, prueba de regresión que reproduce el caso corregido y evidencia posterior.
- [ ] PR2-A3: OWASP ZAP se repite contra la misma aplicación local con alcance comparable; configuración, fecha, salida y limitaciones quedan registradas.
- [ ] PR2-A4: pruebas manuales relevantes se repiten con pasos y resultados comparables.
- [ ] PR2-A5: Pytest y Vitest de regresión pasan, o cualquier fallo queda documentado y bloquea aceptación hasta resolución/aprobación explícita.
- [ ] PR2-A6: comparación inicial/final muestra por hallazgo el estado y evidencia antes/después, incluidos falsos positivos justificados y riesgos pendientes.
- [ ] PR2-A7: ningún riesgo alto/crítico confirmado queda marcado como mitigado sin evidencia; excepciones requieren decisión explícita documentada del propietario.
- [ ] PR2-A8: no se agregan funcionalidades de negocio y los cambios quedan limitados a mitigación y validación.
- [ ] PR2-A9: registros y evidencias siguen los formatos del Harness, con datos sensibles sanitizados.

## Verificación y evidencia
Conservar reporte original de ZAP posterior en ubicación controlada y referencia/hash o metadatos suficientes para identificarlo; versionar un resumen sanitizado. Mantener evidencia inicial inalterada. Registrar comandos, versiones, entorno, alcance, resultados y relación con criterios de aceptación.
