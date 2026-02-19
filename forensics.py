import hashlib

def forensic_analysis():

    first_attack_time = None
    attacker_ips = []
    total_events = 0

    with open("logs.txt", "r") as file:
        for line in file:
            total_events += 1

            if first_attack_time is None:
                first_attack_time = line.split("]")[0].replace("[", "")

            parts = line.split()
            for word in parts:
                if "." in word:
                    attacker_ips.append(word)

    unique_ips = set(attacker_ips)

    # Hash generation
    with open("logs.txt", "rb") as file:
        file_data = file.read()
        file_hash = hashlib.sha256(file_data).hexdigest()

    report_lines = []
    report_lines.append("===== Forensic Investigation Report =====\n")
    report_lines.append(f"First Suspicious Activity Time: {first_attack_time}\n")
    report_lines.append(f"Total Events Logged: {total_events}\n")
    report_lines.append(f"Unique Attacker IPs: {unique_ips}\n")
    report_lines.append(f"Log File SHA256 Hash: {file_hash}\n")
    report_lines.append("=========================================\n")

    with open("forensic_report.txt", "w") as report_file:
        report_file.writelines(report_lines)

    print("Forensic analysis completed. Report saved as forensic_report.txt")

forensic_analysis()
