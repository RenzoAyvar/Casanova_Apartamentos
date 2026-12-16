# Prueba manual de seguridad inicial — PR1

- ID: PR1-MANUAL-001
- Objetivo: API local `http://127.0.0.1:8000` (loopback).
- Fecha: 2026-12-15 (hora local America/Lima).
- Método: iniciar FastAPI sin `ADMIN_PASSWORD_HASH`; enviar solicitudes HTTP GET públicas y un POST de escritura sin cookie de sesión ni CSRF.
- Pasos/comandos equivalentes: `GET /api/health`, `GET /api/buildings`, `GET /api/apartments`; `POST /api/buildings` con JSON válido sin cookies.
- Esperado: salud y catálogos públicos disponibles; escritura anónima rechazada.
- Observado: GET health 200; GET buildings 200; GET apartments 200; POST buildings 401 Unauthorized.
- Resultado: pasó para este control limitado.
- Alcance/limitación: prueba manual puntual de autorización y disponibilidad pública; no sustituye ZAP ni revisión manual completa.
- No se enviaron credenciales, tokens o secretos.
