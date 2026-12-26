# Uptime Checker Script

A simple Python script that reads a list of websites from `sites.txt` and checks their uptime and response time.

## Explanation

This script is designed to monitor website availability from the command line. It reads a list of URLs from a separate configuration file (`sites.txt`), sends an HTTP GET request to each website with a 5-second timeout, and measures how long each site takes to respond in milliseconds.

- If a site returns a status code below 400, it is marked as **UP**.
- If a site returns a status code of 400 or higher, times out, or fails to connect, it is caught safely using `try/except` and marked as **DOWN** without crashing the script.
- The script exits with code `0` if all sites are UP, and code `1` if any site is DOWN, making it ready for automation pipelines.

## Setup & Run

1. Install dependencies:

```bash
pip install -r requirements.txt
## Output Screenshot
![Screenshot](screenshot.png)