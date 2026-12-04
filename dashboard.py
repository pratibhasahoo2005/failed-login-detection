import csv
from collections import defaultdict

ip_data = defaultdict(lambda: {"failed": 0, "success": 0})
total = 0
failed = 0
success = 0

with open("sample_logs.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total += 1
        ip = row["source_ip"]
        result = row["result"].strip().lower()

        if result == "failed":
            failed += 1
            ip_data[ip]["failed"] += 1
        elif result == "success":
            success += 1
            ip_data[ip]["success"] += 1

rows = ""

for ip, data in ip_data.items():
    failures = data["failed"]
    successes = data["success"]

    if failures >= 3 and successes > 0:
        severity = "HIGH"
    elif failures >= 3:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    rows += f"""
    <tr>
        <td>{ip}</td>
        <td>{failures}</td>
        <td>{successes}</td>
        <td class="{severity.lower()}">{severity}</td>
    </tr>
    """

html = f"""
<!DOCTYPE html>
<html>
<head>
<title>Advanced Mini SOC Dashboard</title>
<style>
body {{
    margin: 0;
    padding: 30px;
    font-family: Arial, sans-serif;
    background: #0f172a;
    color: white;
}}
h1 {{ color: #38bdf8; }}
.subtitle {{ color: #94a3b8; }}
.cards {{
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
    margin: 25px 0;
}}
.card {{
    background: #1e293b;
    padding: 25px;
    border-radius: 12px;
    min-width: 160px;
    flex: 1;
}}
.number {{
    font-size: 32px;
    font-weight: bold;
    margin-top: 10px;
}}
table {{
    width: 100%;
    border-collapse: collapse;
    background: #1e293b;
    margin-top: 20px;
}}
th, td {{
    padding: 15px;
    text-align: left;
    border-bottom: 1px solid #334155;
}}
th {{ color: #38bdf8; }}
.high {{ color: #f87171; font-weight: bold; }}
.medium {{ color: #fbbf24; font-weight: bold; }}
.low {{ color: #4ade80; font-weight: bold; }}
.footer {{
    color: #94a3b8;
    margin-top: 30px;
    font-size: 13px;
}}
</style>
</head>
<body>

<h1>ADVANCED MINI SOC DASHBOARD</h1>
<p class="subtitle">Authentication Log Monitoring and Threat Analysis</p>

<div class="cards">
    <div class="card">Total Events
        <div class="number">{total}</div>
    </div>
    <div class="card">Failed Logins
        <div class="number">{failed}</div>
    </div>
    <div class="card">Successful Logins
        <div class="number">{success}</div>
    </div>
</div>

<h2>IP-Based Risk Analysis</h2>

<table>
<tr>
    <th>Source IP</th>
    <th>Failed Logins</th>
    <th>Successful Logins</th>
    <th>Risk Severity</th>
</tr>
{rows}
</table>

<p class="footer">
Mini SOC Project | Python Authentication Log Analyzer
</p>

</body>
</html>
"""

with open("dashboard.html", "w") as file:
    file.write(html)

print("Professional SOC Dashboard created successfully!")