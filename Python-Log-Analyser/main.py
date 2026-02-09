from log_parser import parse_log
from detector import detected_failed_logins
from reporter import print_alerts, export_alerts_to_csv
import os

def main():
    logs = parse_log("Log Analyser/logs/auth.log")

    max_thresh = int(input("Enter maximum threshold: "))
    failed_attempts, alerts, potential_risk = detected_failed_logins(logs, max_thresh)

    print("Failed attempts per IP:", failed_attempts)
    print_alerts(alerts, potential_risk)

    export_alerts_to_csv(alerts, potential_risk)

if __name__ == "__main__":
    main()
