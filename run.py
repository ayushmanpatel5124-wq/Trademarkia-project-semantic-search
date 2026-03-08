import subprocess
import sys
import time

print("Starting FastAPI backend...")

backend = subprocess.Popen([
    sys.executable,
    "-m",
    "uvicorn",
    "app.main:app",
    "--reload",
    "--port",
    "8000"
])

# give backend time to start
time.sleep(3)

print("Starting Streamlit UI...")

frontend = subprocess.Popen([
    sys.executable,
    "-m",
    "streamlit",
    "run",
    "ui.py"
])

print("Servers started successfully.")
print("FastAPI → http://127.0.0.1:8000")
print("UI → http://localhost:8501")

# keep script alive
try:
    backend.wait()
except KeyboardInterrupt:
    print("\nStopping servers...")
    backend.terminate()
    frontend.terminate()