![Tests](https://github.com/Otuu02/uptime-checker/actions/workflows/test.yml/badge.svg)

# Uptime Checker Script

A Python-based website uptime monitor containerised with Docker, saving check history to a JSON file.

## Explanation

- Reads URLs from `sites.txt`
- Sends HTTP GET requests with a configurable timeout (`TIMEOUT` env var, default `5`)
- Marks sites UP if status < 400, DOWN if >= 400 or on connection/timeout errors
- Appends each check to `results/history.json` via a Docker volume
- Handles missing or corrupted history files gracefully
- Exits `0` if all UP, `1` if any DOWN

## Setup & Run (Local)

1. Install dependencies:
pip install -r requirements.txt

text

2. Run:
python check.py

text

## Docker Usage (Week 2)

1. Build the image:
docker build -t uptimewatch .

text

2. Run with volume:
docker run --rm -v ./results:/app/results uptimewatch

text

*(Windows Git Bash: `MSYS_NO_PATHCONV=1 docker run --rm -v "C:/Users/LENOVO/OneDrive/Desktop/uptime-checker/results:/app/results" uptimewatch`)*

3. Change timeout without rebuilding:
docker run --rm -e TIMEOUT=2 -v ./results:/app/results uptimewatch

text

## Tests & Scheduled Monitoring (Week 3)

- **Test workflow**: Runs `ruff` linting and `pytest` on every push and pull request.
- **Monitor workflow**: Runs every 30 minutes (`*/30 * * * *`) and on manual `workflow_dispatch`, saving results to `results/history.json` even if a site is down.

Run tests locally:
```bash
pytest -q
ruff check check.py tests/test_check.py
Example History (results/history.json)
json
[
  {
    "timestamp": "2026-12-28T20:40:08.371940+00:00",
    "site": "https://google.com",
    "status": "UP",
    "code": 200,
    "response_time_ms": 3208
  }
]
Output Screenshot
https://screenshot.png/

Internship
This project was built during the remote DevOps internship at SkillMe. Each weekly milestone was reviewed and approved by the SkillMe team.

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=3944
## Internship

This project was built during the remote [DevOps internship](https://www.skill-me-intern.in/internships/devops?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe DevOps internship](https://img.shields.io/static/v1?label=SkillMe&message=DevOps%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=3944)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=3944
