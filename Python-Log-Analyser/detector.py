def detected_failed_logins(logs, threshold):
    failed_attempts = {}
    successful_ips = set()

    for line in logs:
        line_lower = line.lower()
        parts = line.split()
        if len(parts) < 4: continue
        ip = parts[-4]

        if 'failed password' in line_lower:
            failed_attempts[ip] = failed_attempts.get(ip, 0) + 1
        elif 'accepted password' in line_lower:
            successful_ips.add(ip)


    potential_risk = [
        ip for ip, count in failed_attempts.items() 
        if count < threshold and ip in successful_ips
    ]
    alerts = {ip: count for ip, count in failed_attempts.items() if count >= threshold}
    return failed_attempts, alerts, potential_risk