import sys
import time
import requests

def check_sites(filename="sites.txt"):
    with open(filename, "r") as f:
        sites = [line.strip() for line in f if line.strip()]

    any_down = False
    print(f"{'SITE':<45} {'STATUS':<8} {'CODE':<6} {'TIME (ms)'}")
    print("-" * 75)

    for site in sites:
        start = time.time()
        try:
            response = requests.get(site, timeout=5)
            elapsed_ms = int((time.time() - start) * 1000)
            if response.status_code >= 400:
                any_down = True
                print(f"{site:<45} {'DOWN':<8} {response.status_code:<6} {elapsed_ms}")
            else:
                print(f"{site:<45} {'UP':<8} {response.status_code:<6} {elapsed_ms}")
        except requests.exceptions.RequestException:
            elapsed_ms = int((time.time() - start) * 1000)
            any_down = True
            print(f"{site:<45} {'DOWN':<8} {'ERR':<6} {elapsed_ms}")

    sys.exit(1 if any_down else 0)

if __name__ == "__main__":
    check_sites()