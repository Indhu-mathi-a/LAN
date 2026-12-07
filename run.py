"""Unified single-command runner for IntraSocial (FastAPI REST API + Streamlit UI)."""

from __future__ import annotations

from pathlib import Path
import signal
import subprocess
import sys
import time

from intrasocial.config import settings


def main() -> int:
    root_dir = Path(__file__).resolve().parent
    lan_ip = settings.lan_ip

    api_cmd = [
        sys.executable,
        "-m",
        "uvicorn",
        "intrasocial.api.main:app",
        "--host",
        settings.host,
        "--port",
        str(settings.api_port),
    ]
    ui_cmd = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        str(root_dir / "intrasocial" / "ui" / "app.py"),
        "--server.address",
        settings.host,
        "--server.port",
        str(settings.ui_port),
        "--server.headless",
        "true",
        "--browser.gatherUsageStats",
        "false",
    ]

    print("=" * 64)
    print("IntraSocial - LAN Internal Social Media Platform")
    print("=" * 64)
    print(f"Local Web UI : http://127.0.0.1:{settings.ui_port}")
    print(f"LAN Web UI   : http://{lan_ip}:{settings.ui_port}")
    print(f"REST API Docs: http://{lan_ip}:{settings.api_port}/docs")
    print("Press Ctrl+C to stop both services.")
    print("=" * 64)

    api_proc = subprocess.Popen(api_cmd, cwd=str(root_dir))
    time.sleep(1.0)
    ui_proc = subprocess.Popen(ui_cmd, cwd=str(root_dir))

    def _shutdown(*_: object) -> None:
        for proc in (ui_proc, api_proc):
            if proc.poll() is None:
                proc.terminate()

    signal.signal(signal.SIGINT, _shutdown)
    signal.signal(signal.SIGTERM, _shutdown)

    try:
        while True:
            if api_proc.poll() is not None:
                print("REST API process exited.")
                _shutdown()
                return api_proc.returncode or 1
            if ui_proc.poll() is not None:
                print("Streamlit UI process exited.")
                _shutdown()
                return ui_proc.returncode or 1
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nShutting down IntraSocial...")
        _shutdown()
        for proc in (ui_proc, api_proc):
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
