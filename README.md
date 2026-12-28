
Uptime Checker Script

A simple Python script that reads a list of websites from `sites.txt` and checks their uptime and response time.

## Explanation

This script monitors website availability from the command line. It reads URLs from `sites.txt`, sends an HTTP GET request with a 5-second timeout, and measures response time in milliseconds.

- Status code below 400 = **UP**
- Status code 400+, timeout, or connection error = **DOWN** (handled safely with `try/except`)
- Exits with code `0` if all sites are UP, or `1` if any site is DOWN.

## Setup & Run

1. Install dependencies:
pip install -r requirements.txt

text

2. Run the script:
python check.py

text

3. Check exit code:
echo $?

text

## Output Screenshot

![Uptime Checker Output](screenshot.png)
## Internship

This project was built during the remote [DevOps internship](https://www.skill-me-intern.in/internships/devops?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe DevOps internship](https://img.shields.io/static/v1?label=SkillMe&message=DevOps%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=3944)

<<<<<<< Updated upstream
Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=3944
=======
Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=3944
>>>>>>> Stashed changes
