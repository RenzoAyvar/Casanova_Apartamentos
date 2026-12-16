# CasaNova

Aplicación local para gestionar edificios y departamentos y consultar el catálogo con mapa.

## Requisitos
- Windows 10/11, Python 3.11 o posterior y Node.js LTS.
- Conectividad para cargar fuentes y teselas públicas de OpenStreetMap. No se requiere cuenta de servicios pagos.

## Backend (PowerShell)
```powershell
cd backend
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Genera localmente un hash Argon2id sin mostrar la contraseña mientras se escribe (la salida contiene el hash, trátalo como secreto):
```powershell
python -c "from getpass import getpass; from argon2 import PasswordHasher; print(PasswordHasher().hash(getpass('Contraseña: ')))"
```
Copia la salida directamente a la entrada segura de PowerShell, sin guardarla en el repositorio:
```powershell
$env:ADMIN_PASSWORD_HASH = Read-Host 'Pega el hash Argon2id (entrada local)'
```
No pongas contraseña ni hash en comandos, archivos, incidencias o logs. Para habilitar cookies `Secure`, configura HTTPS/proxy local y `$env:CASANOVA_HTTPS = 'true'`. Por defecto se usa `backend/casanova.db`; puede cambiarse con `CASANOVA_DATABASE_URL`.

Inicia API:
```powershell
python -m uvicorn app.main:app --reload
```
API: `http://localhost:8000`; documentación interactiva local: `/docs`.

Pruebas backend:
```powershell
python -m pytest
```

## Frontend (otra ventana PowerShell)
```powershell
cd frontend
npm install
npm run dev
```
Abre `http://localhost:5173`. El catálogo público está disponible sin sesión. Las operaciones administrativas requieren `ADMIN_PASSWORD_HASH` configurada en la ventana del backend.

Pruebas y compilación frontend:
```powershell
npm test
npm run build
```

## Seguridad local
La aplicación es para uso local. No expongas el servidor de desarrollo a redes públicas. No hay usuario predeterminado. Sin `ADMIN_PASSWORD_HASH`, las operaciones administrativas quedan deshabilitadas y el catálogo sigue siendo público. Las sesiones se guardan en SQLite, vencen absolutamente a los 30 minutos y se revocan al cerrar sesión. No commitees `.env`, hashes, contraseñas ni bases de datos locales.
