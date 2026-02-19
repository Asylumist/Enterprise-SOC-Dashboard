def analyze_real_logs():

    ip_attempts = {}
    sql_detected = False

    with open("apache_logs.txt", "r") as file:
        for line in file:

            parts = line.split()
            ip = parts[0]
            status_code = parts[-1]

            # Count 401 responses (Brute force detection)
            if status_code == "401":
                if ip not in ip_attempts:
                    ip_attempts[ip] = 0
                ip_attempts[ip] += 1

            # Detect SQL Injection pattern
            if "OR 1=1" in line:
                sql_detected = True

    print("\n===== Real Log Analysis Report =====")

    for ip, count in ip_attempts.items():
        if count > 5:
            print(f"Brute Force Detected from {ip} ({count} failed attempts)")

    if sql_detected:
        print("SQL Injection Pattern Detected")

    print("=====================================\n")
