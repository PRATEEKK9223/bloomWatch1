# run_backend.ps1
# Convenience script to setup and run the backend on Windows (PowerShell)
# Usage: Open PowerShell in this folder and run: .\run_backend.ps1

# 1) Ensure Python 3.11 is available as 'py -3.11'
# 2) Create venv (if missing)
if (-not (Test-Path -Path .\.venv)) {
    py -3.11 -m venv .venv
}

# 3) Ensure script execution policy allows activation
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force

# 4) Activate venv
. .\.venv\Scripts\Activate.ps1

# 5) Upgrade pip and packaging
python -m pip install --upgrade pip setuptools wheel

# 6) Install requirements
pip install -r requirements.txt

# 7) Start the server (no reload to avoid subprocess import race)
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
