import csv
import os

def export_alerts_to_csv(alerts, potential_risk, output_file="alerts.csv"):
    os.makedirs("output", exist_ok=True)
    file_path = os.path.join("output", output_file)

    with open(file_path, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["IP Address", "Failed Attempts", "Risk Type"])

        for ip, count in alerts.items():
            writer.writerow([ip, count, "Brute Force Suspected"])

        for ip in potential_risk:
            writer.writerow([ip, "Below Threshold", "Failed then Successful Login"])

    print(f"[INFO] Alerts exported to {file_path}")

def print_alerts(alerts, potential_risk):
    if not alerts and not potential_risk:
        print("No suspicious activity detected.")
        return

    for ip, count in alerts.items():
        print(f"[ALERT] {ip} had {count} failed login attempts")

    for ip in potential_risk:
        print(f"[WARNING] {ip} had failed attempts then logged in successfully")
