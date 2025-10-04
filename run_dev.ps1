# run_dev.ps1
# Starts backend and frontend in separate PowerShell windows for local development.
# Usage: From repository root run: .\run_dev.ps1

$root = Split-Path -Parent $MyInvocation.MyCommand.Definition

# Backend command: use the helper to create/activate venv and run uvicorn
$backendCmd = "cd `"$root\backend`"; .\run_backend.ps1"

# Frontend command: run npm dev server
$frontendCmd = "cd `"$root\frontend`"; npm run dev"

Write-Host "Starting backend in a new PowerShell window..."
Start-Process -FilePath "powershell.exe" -ArgumentList "-NoExit","-Command",$backendCmd

Start-Sleep -Milliseconds 500

Write-Host "Starting frontend in a new PowerShell window..."
Start-Process -FilePath "powershell.exe" -ArgumentList "-NoExit","-Command",$frontendCmd

Write-Host "Both processes started. Check the new windows for logs."
