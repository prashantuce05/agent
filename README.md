## Banking Agent — Local development (no Docker)

This repo contains a demo: a mock bank service (`mockbank`), a backend FastAPI app (`backend`), and a Next.js frontend (`frontend`).

These instructions show how to run the full stack locally on Windows (PowerShell) without Docker.

Prerequisites
- Python 3.10+ (tested on 3.14)
- Node.js LTS (for the frontend)
- Git and PowerShell on Windows

Quick overview
- `mockbank/` — simple FastAPI service that exposes endpoints used by the backend.
- `backend/` — FastAPI app that runs the workflow and talks to `mockbank`.
- `frontend/` — Next.js app (App Router) calling the backend API.

1) Python virtualenv and install dependencies (PowerShell)

Open PowerShell in the repository root and run:

```powershell
python -m venv .venv

# (Optional) allow script execution for this session so Activate.ps1 can run
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process -Force

# Activate the venv (optional - you can also call the venv python.exe directly)
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install Python dependencies
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

2) Start services

We include a PowerShell helper that launches mockbank, backend, and the frontend in separate windows. From the repository root run:

```powershell
# Recommended (runs all services in separate windows)
powershell -ExecutionPolicy Bypass -File .\start-all.ps1

# Or start services individually (foreground)
# Mockbank (9000)
.\.venv\Scripts\python.exe -m uvicorn mockbank.main:app --reload --host 127.0.0.1 --port 9000

# Backend (8000)
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000

# Frontend (3000)
cd frontend
npm install
npm run dev
```

3) Start the backend (port 8000)

```powershell
# Foreground
.\.venv\Scripts\python.exe -m uvicorn main:app --app-dir backend --host 127.0.0.1 --port 8000 --reload

# Background
Start-Process -NoNewWindow -FilePath .\.venv\Scripts\python.exe -ArgumentList '-m','uvicorn','main:app','--host','127.0.0.1','--port','8000','--reload' -WorkingDirectory "$PWD\backend"

# Verify
Invoke-RestMethod http://localhost:8000/ | ConvertTo-Json -Depth 2
```

4) Start the frontend (Next.js, port 3000)

```powershell
cd frontend
npm install
npm run dev
```

Notes and troubleshooting
- CORS: The backend uses permissive CORS for development (allow-all). In production lock this down.
- `crewai` package: This repo includes a minimal local stub at `backend/crewai.py`. If you have a real `crewai` package or LLM backend, remove the stub and install/configure the real package.
- PowerShell execution policy: If `Activate.ps1` or `npm` scripts are blocked, either set `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force` for the session, or invoke executables directly (`.\.venv\Scripts\python.exe` and `npm.cmd`).
- If services stop unexpectedly, re-launch them using the `Start-Process` commands with the appropriate working directory.

Optional
- `start-all.ps1` — helper to launch mockbank, backend, and frontend in separate PowerShell windows. If PowerShell blocks scripts, run it with:

```powershell
powershell -ExecutionPolicy Bypass -File .\start-all.ps1
```

If something fails, paste terminal logs and I’ll help diagnose.
# Banking Agent — Mock Bank Service

This repository contains a small mock bank service (`mockbank`) used by the Banking Agent project.

This README shows how to set up the Python environment on Windows (PowerShell), install dependencies, and run the mock bank FastAPI service.

## Requirements
- Python 3.10+ (tested on 3.14)
- PowerShell (Windows)

## Setup (PowerShell)
Open a PowerShell terminal in the repository root (the folder that contains `mockbank/`).

1. (Optional but recommended) Create and activate a virtual environment:

```powershell
# Create a venv named .venv
python -m venv .venv

# Allow running the activation script for this session if needed
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process -Force

# Activate the venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run the mock bank service
From the repository root, start the server with uvicorn. The ASGI app is `app` in `mockbank/main.py`.

```powershell
# Foreground (shows logs)
python -m uvicorn mockbank.main:app --reload --host 127.0.0.1 --port 8000

# Background (Start-Process, leaves current shell free)
Start-Process -NoNewWindow -FilePath python -ArgumentList '-m','uvicorn','mockbank.main:app','--host','127.0.0.1','--port','8000','--reload'
```

## Verify it's running

```powershell
Invoke-RestMethod http://127.0.0.1:8000/accounts/summary | ConvertTo-Json -Depth 4
```

## Notes
- If you see `The term 'uvicorn' is not recognized`, prefer `python -m uvicorn` which runs uvicorn from the active Python interpreter. Installing `uvicorn` may add `uvicorn.exe` to your Scripts folder which may not be on PATH.
- To make the development environment reproducible for others, `requirements.txt` pins the core dependencies.

## Docker
The repository no longer includes maintained Docker Compose setup. Run the services locally using the PowerShell instructions above (mockbank, backend, frontend). If you need Docker support, consider re-adding compose files and maintaining them separately.

## Start/Stop helper scripts (PowerShell)
Two helper scripts are included at the repo root to make local development easier:

- `start-mockbank.ps1` — activates `.venv` if present and starts the uvicorn server in the background.
- `stop-mockbank.ps1` — finds and stops running uvicorn processes matching `mockbank.main:app`.

Usage:

```powershell
# Start (optionally specify port)
.\start-mockbank.ps1 -Port 8000

# Stop
.\stop-mockbank.ps1
```

These scripts are simple conveniences; feel free to adapt them to your workflow.

## Cross-platform helpers
In addition to the PowerShell scripts, simple POSIX-compatible helpers and a `Makefile` are included for *nix/macOS workflows:

- `start-mockbank.sh` — starts the service in the background and writes a `.mockbank.pid` file.
- `stop-mockbank.sh` — stops the service by PID or by searching running processes.
- `Makefile` — convenience targets: `make start`, `make stop`, `make docker-up`, `make docker-down`.

Make sure POSIX scripts are executable on your system before running:

```bash
chmod +x start-mockbank.sh stop-mockbank.sh
```

Git ignores common dev artifacts; `.venv/` is included in `.gitignore`.

