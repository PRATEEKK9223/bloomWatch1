Backend setup (Windows - PowerShell)

Steps to run locally:

1. Install Python 3.11 (if not present)
   - Using winget: winget install --id Python.Python.3.11 -e
   - Or download from python.org and install (add to PATH)

2. From repository folder run:

```powershell
cd C:\Prajwal\bloomWatch1\backend
py -3.11 -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
. .\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Notes:
- We recommend using the included venv (`.venv`) to avoid system Python conflicts.
- Start without `--reload` to avoid reloader subprocess races that may show transient import errors during development.
- If you must use Python 3.12, you'll likely need to upgrade some pinned packages (e.g., numpy) or install build tools; using Python 3.11 is the easiest path.
