from pathlib import Path
import os, subprocess, sys, time, webbrowser, urllib.request

ROOT = Path(__file__).resolve().parent
PROJECTS = [("01_university_erp", 5001), ("02_unimate", 5002), ("03_exampro", 5003), ("04_placementhub", 5004), ("05_lost_found", 5005)]
processes = []

def stop_all():
    for proc in processes:
        if proc.poll() is None:
            proc.terminate()
    for proc in processes:
        try: proc.wait(timeout=3)
        except Exception: proc.kill()

try:
    print("Checking/installing required Flask package...", flush=True)
    subprocess.check_call([sys.executable, "-m", "pip", "install", "Flask>=3.0,<4.0"])
    for folder, port in PROJECTS:
        env = os.environ.copy(); env["PORT"] = str(port)
        log = open(ROOT / (folder + ".log"), "w", encoding="utf-8")
        proc = subprocess.Popen([sys.executable, "app.py"], cwd=ROOT / folder, env=env, stdout=log, stderr=subprocess.STDOUT)
        processes.append(proc)
    portfolio = subprocess.Popen([sys.executable, "-m", "http.server", "8000", "--bind", "127.0.0.1", "--directory", str(ROOT / "portfolio")])
    processes.append(portfolio)
    print("Starting servers; please wait...", flush=True)
    urls = [f"http://127.0.0.1:{port}/" for _, port in PROJECTS] + ["http://127.0.0.1:8000/"]
    for url in urls:
        ready = False
        for _ in range(30):
            try:
                with urllib.request.urlopen(url, timeout=1) as response:
                    if response.status == 200: ready = True; break
            except Exception: time.sleep(1)
        if not ready:
            raise RuntimeError(f"Server did not start: {url}. Check the matching .log file in this folder.")
    print("All five projects and portfolio are running.", flush=True)
    print("Portfolio: http://127.0.0.1:8000", flush=True)
    print("Keep this black window open. Press Ctrl+C to stop everything.", flush=True)
    webbrowser.open("http://127.0.0.1:8000/")
    while True: time.sleep(1)
except KeyboardInterrupt:
    print("Stopping servers...", flush=True)
except Exception as exc:
    print("STARTUP ERROR:", exc, flush=True)
    print("Make sure internet is available for the first-time Flask installation and that ports 5001-5005 and 8000 are free.", flush=True)
    input("Press Enter to close...")
finally:
    stop_all()
