Advanced Mini SOC – Authentication Log Analyzer

A Python-based beginner-friendly Security Operations Center (SOC) project that analyzes authentication logs, detects suspicious login patterns, classifies risk severity, and generates security alerts.

Project Overview

This project simulates a basic SOC monitoring workflow by analyzing authentication log data and identifying potentially suspicious login activities.

It detects repeated failed login attempts, performs time-based analysis, investigates login patterns, and generates an HTML dashboard for security monitoring.

Project Objectives

- Detect repeated failed login attempts.
- Identify suspicious login patterns within a 5-minute window.
- Investigate successful logins associated with repeated failures.
- Classify IP-based activity into HIGH, MEDIUM, and LOW risk.
- Generate security alerts and investigation reports.
- Visualize authentication activity through an HTML dashboard.

Key Features

1. Failed Login Detection: Identifies IP addresses with repeated failed login attempts.
2. Time-Based Detection: Detects three or more failed attempts within a 5-minute window.
3. Login Investigation: Identifies IP addresses with both repeated failures and successful logins.
4. Risk Severity Classification: Assigns HIGH, MEDIUM, or LOW severity using project-defined rules.
5. Alert Generation: Saves detection results in "alerts.txt".
6. SOC Dashboard: Displays total events, failed logins, successful logins, IP activity, and risk severity.
7. MITRE ATT&CK Mapping: Maps the brute-force detection concept to MITRE ATT&CK technique T1110.

Technologies Used

- Python
- CSV
- HTML
- CSS
- Visual Studio Code
- GitHub
- GitHub Pages
- MITRE ATT&CK Framework

Project Structure

failed-login-detection/
├── dashboard.html
├── dashboard.py
├── detect.py
├── sample_logs.csv
├── alerts.txt
├── investigation_report.md
├── mitre_mapping.md
└── README.md

How to Run the Project

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run the detection script:

python detect.py

5. Generate the dashboard:

python dashboard.py

6. Open "dashboard.html" in your web browser.

Sample Detection Results

Source IP| Failed Attempts| Successful Logins| Risk
192.0.2.10| 4| 1| HIGH
192.0.2.20| 0| 1| LOW
192.0.2.30| 0| 1| LOW
192.0.2.40| 1| 0| LOW

Live SOC Dashboard

"View Live SOC Dashboard" (https://pratibhasahoo2005.github.io/failed-login-detection/dashboard.html)

MITRE ATT&CK Mapping

- Tactic: Credential Access
- Technique: T1110 – Brute Force

Learning Outcomes

- Understanding authentication log analysis.
- Learning basic SOC detection techniques.
- Identifying suspicious login patterns.
- Understanding IP-based risk classification.
- Generating security alerts and investigation reports.
- Building a basic security monitoring dashboard.

Project Limitations

This is an educational project that uses synthetic sample log data. Its detection rules are basic and do not confirm that an actual attack has occurred. It is not a production-ready SIEM solution.

Author

Pratibha Sahoo

Cybersecurity Learner | Aspiring SOC Analyst

GitHub: "pratibhasahoo2005" (https://github.com/pratibhasahoo2005)
