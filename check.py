import json
import os
import sys
import time
from datetime import datetime, timezone
import requests

DEFAULT_TIMEOUT = float(os.environ.get("TIMEOUT", "5"))
DEFAULT_SITES_FILE = os.environ.get("SITES_FILE", "sites.txt")
DEFAULT_RESULTS_FILE = os.environ.get("RESULTS_FILE", "results/history.json")


def check_site(url, timeout=DEFAULT_TIMEOUT):
    start = time.time()
    try:
        response = requests.get(url, timeout=timeout)
        elapsed_ms = int((time.time() - start) * 1000)
        if response.status_code >= 400:
            return {
                "site": url,
                "status": "DOWN",
                "code": response.status_code,
                "response_time_ms": elapsed_ms,
            }
        return {
            "site": url,
            "status": "UP",
            "code": response.status_code,
            "response_time_ms": elapsed_ms,
        }
    except requests.exceptions.RequestException:
        elapsed_ms = int((time.time() - start) * 1000)
        return {
            "site": url,
            "status": "DOWN",
            "code": "ERR",
            "response_time_ms": elapsed_ms,
        }


def load_sites(path=DEFAULT_SITES_FILE):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def load_history(path=DEFAULT_RESULTS_FILE):
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: results file missing or corrupted. Starting fresh history.")
        return []


def save_history(history, path=DEFAULT_RESULTS_FILE):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)


def run_checks(sites_file=DEFAULT_SITES_FILE, results_file=DEFAULT_RESULTS_FILE, timeout=DEFAULT_TIMEOUT):
    sites = load_sites(sites_file)
    if not sites:
        print(f"Error: no sites found in {sites_file}.")
        return 2

    history = load_history(results_file)
    run_time = datetime.now(timezone.utc).isoformat()
    any_down = False

    print(f"{'SITE':<45} {'STATUS':<8} {'CODE':<6} {'TIME (ms)'}")
    print("-" * 75)

    for site in sites:
        result = check_site(site, timeout=timeout)
        if result["status"] == "DOWN":
            any_down = True

        print(
            f"{result['site']:<45} {result['status']:<8} "
            f"{str(result['code']):<6} {result['response_time_ms']}"
        )

        result["timestamp"] = run_time
        history.append(result)

    save_history(history, results_file)
    return 1 if any_down else 0


if __name__ == "__main__":
    sys.exit(run_checks())