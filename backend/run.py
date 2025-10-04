import os
import sys

try:
    import uvicorn
except ModuleNotFoundError:
    sys.stderr.write("\nERROR: 'uvicorn' is not installed in the active Python environment.\n")
    sys.stderr.write("It looks like you ran 'python run.py' with a system Python that doesn't have the project's dependencies.\n")
    sys.stderr.write("Please activate the project's virtual environment and run again. Example (PowerShell):\n")
    sys.stderr.write("  cd backend\n")
    sys.stderr.write("  .\\.venv\\Scripts\\Activate.ps1\n")
    sys.stderr.write("  python run.py\n\n")
    sys.stderr.write("Or run with the venv Python directly:\n")
    sys.stderr.write("  .\\.venv\\Scripts\\python.exe run.py\n\n")
    sys.stderr.write("You can also use the helper script: .\\run_backend.ps1\n\n")
    sys.exit(1)


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Auto-reload for development
        log_level="info"
    )