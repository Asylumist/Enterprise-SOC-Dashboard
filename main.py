import attack_simulator
import detection_engine
import forensics
import report_generator

def menu():
    while True:
        print("\n===== Integrated Cyber Attack Simulation Platform =====")
        print("1. Generate Attack Logs")
        print("2. Run Detection Engine")
        print("3. Perform Forensic Analysis")
        print("4. Generate Incident Report")
        print("5. Run Complete System")
        print("6. Exit")
        print("7. Clear Detection Report")

        choice = input("Select an option: ")

        if choice == "1":
            attack_simulator.generate_logs()

        elif choice == "2":
            detection_engine.detect_attacks()

        elif choice == "3":
            forensics.forensic_analysis()

        elif choice == "4":
            report_generator.generate_report()

        elif choice == "5":
            attack_simulator.generate_logs()
            detection_engine.detect_attacks()
            forensics.forensic_analysis()
            report_generator.generate_report()

        elif choice == "6":
            print("Exiting system...")
            break

        elif choice == "7":
            open("detection_report.txt", "w").close()
            print("Detection report cleared successfully.")

        else:
            print("Invalid option. Try again.")

menu()
