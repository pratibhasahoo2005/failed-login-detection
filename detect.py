import csv
from datetime import datetime, timedelta

failed_attempts = {}
successful_logins = {}
login_events = []

with open("sample_logs.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        ip = row["source_ip"]
        username = row["username"]
        result = row["result"].strip().lower()

        login_time = datetime.strptime(row["time"], "%H:%M")

        login_events.append({
            "ip": ip,
            "username": username,
            "result": result,
            "time": login_time
        })

        if result == "failed":
            failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

        elif result == "success":
            successful_logins[ip] = successful_logins.get(ip, 0) + 1


alerts = []

alerts.append("===== MINI SOC LOGIN ANALYZER =====")

for ip, count in failed_attempts.items():
    if count >= 3:
        alerts.append("\nALERT: Possible Brute Force Activity")
        alerts.append("Source IP: " + ip)
        alerts.append("Failed Attempts: " + str(count))


alerts.append("\n===== TIME-BASED DETECTION =====")

for ip in failed_attempts:
    ip_events = [
        event for event in login_events
        if event["ip"] == ip and event["result"] == "failed"
    ]

    ip_events.sort(key=lambda event: event["time"])

    for i in range(len(ip_events)):
        window_start = ip_events[i]["time"]
        window_end = window_start + timedelta(minutes=5)

        window_events = [
            event for event in ip_events
            if window_start <= event["time"] <= window_end
        ]

        if len(window_events) >= 3:
            alerts.append("TIME-BASED ALERT: Repeated failures within 5 minutes")
            alerts.append("Source IP: " + ip)
            alerts.append("Failed Attempts in Window: " + str(len(window_events)))
            break


alerts.append("\n===== LOGIN INVESTIGATION =====")

for ip, count in failed_attempts.items():
    if count >= 3 and ip in successful_logins:
        alerts.append("INVESTIGATE: Success after repeated failures")
        alerts.append("Source IP: " + ip)
        alerts.append("Failed Attempts: " + str(count))
        alerts.append("Successful Logins: " + str(successful_logins[ip]))

alerts.append("\n===== RISK SEVERITY CLASSIFICATION =====")

for ip, count in failed_attempts.items():

    if count >= 3 and ip in successful_logins:
        severity = "HIGH"

    elif count >= 3:
        severity = "MEDIUM"

    else:
        severity = "LOW"

    alerts.append("Source IP: " + ip)
    alerts.append("Risk Severity: " + severity)

for alert in alerts:
    print(alert)

with open("alerts.txt", "w") as report:
    report.write("\n".join(alerts))

print("\nAlert report saved successfully!")