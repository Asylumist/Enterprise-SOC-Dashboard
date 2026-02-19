def detect_attacks():

    failed_login_count = 0
    failed_login_ip = None

    sql_injection_ip = None
    port_scan_ip = None
    privilege_escalation_ip = None

    report_lines = []

    with open("logs.txt", "r") as file:
        for line in file:

            if "Failed login" in line:
                failed_login_count += 1
                failed_login_ip = line.split()[-1]

            if "SQL Injection" in line:
                sql_injection_ip = line.split()[-1]

            if "Port scan" in line:
                port_scan_ip = line.split()[-1]

            if "Privilege escalation" in line:
                privilege_escalation_ip = line.split()[-1]

    report_lines.append("===== Detection Report =====\n")

    if failed_login_count > 5:
        report_lines.append("Attack Type: Brute Force\n")
        report_lines.append(f"Attacker IP: {failed_login_ip}\n")
        report_lines.append(f"Attempts: {failed_login_count}\n")
        report_lines.append("Severity: High\n\n")

    if sql_injection_ip:
        report_lines.append("Attack Type: SQL Injection\n")
        report_lines.append(f"Attacker IP: {sql_injection_ip}\n")
        report_lines.append("Severity: Critical\n\n")

    if port_scan_ip:
        report_lines.append("Attack Type: Port Scanning\n")
        report_lines.append(f"Attacker IP: {port_scan_ip}\n")
        report_lines.append("Severity: Medium\n\n")

    if privilege_escalation_ip:
        report_lines.append("Attack Type: Privilege Escalation\n")
        report_lines.append(f"Attacker IP: {privilege_escalation_ip}\n")
        report_lines.append("Severity: Critical\n\n")

    report_lines.append("=============================\n")

    # Save report to file
    with open("detection_report.txt", "w") as report_file:
        report_file.writelines(report_lines)

    print("Detection completed. Report saved as detection_report.txt")


detect_attacks()
