from datetime import datetime

def generate_logs():

    attacks = [
        "Failed login from 192.168.1.5",
        "Failed login from 192.168.1.5",
        "Failed login from 192.168.1.5",
        "Failed login from 192.168.1.5",
        "Failed login from 192.168.1.5",
        "Failed login from 192.168.1.5",
        "SQL Injection attempt from 10.0.0.3",
        "Port scan detected from 172.16.0.8",
        "Privilege escalation attempt from 192.168.1.10"
    ]

    with open("logs.txt", "w") as file:
        for attack in attacks:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"[{timestamp}] {attack}\n"
            file.write(log_entry)

    print("Logs generated successfully.")

generate_logs()
