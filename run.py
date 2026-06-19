"""Start API + Streamlit dashboard together."""
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"
if not PYTHON.exists():
    PYTHON = Path(sys.executable)

API_HOST = os.getenv("API_HOST", "127.0.0.1")
API_PORT = int(os.getenv("API_PORT", "8000"))
STREAMLIT_PORT = int(os.getenv("STREAMLIT_PORT", "8501"))


def port_available(host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            sock.bind((host, port))
            return True
        except OSError:
            return False


def main():
    if not port_available(API_HOST, API_PORT):
        print(f"ERROR: Port {API_PORT} is already in use.")
        print("Fix options:")
        print(f"  1) Stop the other process, then run again")
        print(f"  2) Use another port:")
        print(f'     $env:API_PORT="8001"')
        print(f'     $env:API_BASE_URL="http://127.0.0.1:8001"')
        print(f"     python run.py")
        sys.exit(1)

    if not port_available("127.0.0.1", STREAMLIT_PORT):
        print(f"ERROR: Port {STREAMLIT_PORT} is already in use (Streamlit).")
        print(f'  Try: $env:STREAMLIT_PORT="8502"; python run.py')
        sys.exit(1)

    print("Starting Energy Forecast stack ...")
    print(f"  API:       http://{API_HOST}:{API_PORT}")
    print(f"  Dashboard: http://localhost:{STREAMLIT_PORT}")
    print("Press Ctrl+C to stop both services.\n")

    api = subprocess.Popen(
        [
            str(PYTHON), "-m", "uvicorn",
            "api.main:app",
            "--host", API_HOST,
            "--port", str(API_PORT),
        ],
        cwd=str(ROOT),
    )
    time.sleep(2)

    if api.poll() is not None:
        print("ERROR: API failed to start. Check messages above.")
        sys.exit(api.returncode or 1)

    ui = subprocess.Popen(
        [
            str(PYTHON), "-m", "streamlit", "run",
            "streamlit_app/app.py",
            "--server.port", str(STREAMLIT_PORT),
            "--server.headless", "true",
        ],
        cwd=str(ROOT),
    )

    try:
        while True:
            api_code = api.poll()
            ui_code = ui.poll()
            if api_code is not None:
                print(f"\nAPI exited (code {api_code}). Stopping dashboard ...")
                break
            if ui_code is not None:
                print(f"\nDashboard exited (code {ui_code}). Stopping API ...")
                break
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down ...")
    finally:
        for proc in (ui, api):
            if proc.poll() is None:
                proc.terminate()
        print("Stopped.")


if __name__ == "__main__":
    main()
