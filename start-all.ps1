<#
Start-all.ps1

Launch mockbank, backend, and frontend in separate PowerShell windows.
Run this from the repo root. If PowerShell blocks scripts, run with:

  powershell -ExecutionPolicy Bypass -File .\start-all.ps1

#>

$ErrorActionPreference = 'Stop'

$root = $PSScriptRoot
$venvPython = Join-Path $root ".venv\Scripts\python.exe"

if (-not (Test-Path $venvPython)) {
    Write-Warning "Virtualenv python not found at $venvPython. Make sure you ran the venv setup step in README.md."
}

Write-Host "Starting mockbank (http://localhost:9000)..."
$mockCmd = "Set-Location -LiteralPath '$root\mockbank'; & '$venvPython' -m uvicorn main:app --host 127.0.0.1 --port 9000 --reload"
Start-Process -FilePath 'powershell.exe' -ArgumentList '-NoExit','-Command',$mockCmd -WindowStyle Normal

Start-Sleep -Milliseconds 300

Write-Host "Starting backend (http://localhost:8000)..."
$backendCmd = "Set-Location -LiteralPath '$root\backend'; & '$venvPython' -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload"
Start-Process -FilePath 'powershell.exe' -ArgumentList '-NoExit','-Command',$backendCmd -WindowStyle Normal

Start-Sleep -Milliseconds 300

Write-Host "Starting frontend (http://localhost:3000)..."
$frontendCmd = "Set-Location -LiteralPath '$root\frontend'; npm.cmd run dev"
Start-Process -FilePath 'powershell.exe' -ArgumentList '-NoExit','-Command',$frontendCmd -WindowStyle Normal

Write-Host "All start commands issued. Check the newly opened windows for logs."
