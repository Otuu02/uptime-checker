import json
import os
import sys
import time
from datetime import datetime, timezone
import requests

TIMEOUT = float(os.environ.get("TIMEOUT", "5"))
SITES_FILE = os.environ.get("SITES_FILE", "sites.txt")
RESULTS_FILE = os.environ.get("RESULTS_FILE", "results/history.json")

def load_history(path):
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: results file missing or corrupted. Starting fresh history.")
        return []

def save_history(path, history):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)

def check_sites():
    if not os.path.exists(SITES_FILE):
        print(f"Error: {SITES_FILE} not found.")
        sys.exit(2)

    with open(SITES_FILE, "r", encoding="utf-8") as f:
        sites = [line.strip() for line in f if line.strip()]

    history = load_history(RESULTS_FILE)
    run_time = datetime.now(timezone.utc).isoformat()
    any_down = False

    print(f"{'SITE':<45} {'STATUS':<8} {'CODE':<6} {'TIME (ms)'}")
    print("-" * 75)

    for site in sites:
        start = time.time()
        try:
            response = requests.get(site, timeout=TIMEOUT)
            elapsed_ms = int((time.time() - start) * 1000)
            status = "UP" if response.status_code < 400 else "DOWN"
            code = response.status_code
            if status == "DOWN":
                any_down = True
        except requests.exceptions.RequestException:
            elapsed_ms = int((time.time() - start) * 1000)
            status = "DOWN"
            code = "ERR"
            any_down = True

        print(f"{site:<45} {status:<8} {str(code):<6} {elapsed_ms}")

        history.append({
            "timestamp": run_time,
            "site": site,
            "status": status,
            "code": code,
            "response_time_ms": elapsed_ms
        })

    save_history(RESULTS_FILE, history)
    sys.exit(1 if any_down else 0)

if __name__ == "__main__":
    check_sites()