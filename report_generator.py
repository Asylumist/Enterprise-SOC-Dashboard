from datetime import datetime

def generate_report():

    incident_id = "IR-" + datetime.now().strftime("%Y%m%d%H%M%S")

    severity = "High"
    impact = "Unauthorized access and system compromise risk."
    mitigation = """1. Enable Multi-Factor Authentication (MFA)
2. Implement Account Lockout Policy
3. Apply Web Application Firewall (WAF)
4. Restrict unnecessary open ports
5. Apply Least Privilege IAM policies
"""

    report_lines = []
    report_lines.append("========== INCIDENT RESPONSE REPORT ==========\n")
    report_lines.append(f"Incident ID: {incident_id}\n")
    report_lines.append(f"Severity Level: {severity}\n")
    report_lines.append(f"Business Impact: {impact}\n")
    report_lines.append("Recommended Mitigation:\n")
    report_lines.append(mitigation)
    report_lines.append("==============================================\n")

    with open("incident_report.txt", "w") as report_file:
        report_file.writelines(report_lines)

    print("Incident response report saved as incident_report.txt")

generate_report()
