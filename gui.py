import tkinter as tk
from tkinter import ttk
import time
import attack_simulator
import detection_engine
import forensics
import report_generator
import real_log_detector


# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Enterprise Security Operations Platform")
root.geometry("1000x650")
root.configure(bg="#f8fafc")
root.resizable(False, False)

# Fade-in animation
root.attributes("-alpha", 0.0)

def fade_in():
    alpha = root.attributes("-alpha")
    if alpha < 1:
        root.attributes("-alpha", alpha + 0.05)
        root.after(30, fade_in)

fade_in()


# ---------------- HEADER ----------------

header = tk.Frame(root, bg="#1e293b", height=60)
version_label = tk.Label(
    header,
    text="v1.0 | Prototype",
    font=("Segoe UI", 9),
    bg="#1e293b",
    fg="#94a3b8"
)
version_label.pack(side="right", padx=120)

header.pack(fill="x")

title = tk.Label(
    header,
    text="Enterprise Cyber Security Operations Dashboard",
    font=("Segoe UI", 14, "bold"),
    bg="#1e293b",
    fg="white"
)
title.pack(side="left", padx=20, pady=15)

status_var = tk.StringVar()
status_var.set("System Secure")

status_label = tk.Label(
    header,
    textvariable=status_var,
    font=("Segoe UI", 10, "bold"),
    bg="#1e293b",
    fg="#22c55e"
)
status_label.pack(side="right", padx=20)


def set_status_secure():
    status_var.set("System Secure")
    status_label.config(fg="#22c55e")


def set_status_threat():
    status_var.set("Threat Detected")
    status_label.config(fg="#ef4444")


# ---------------- MAIN LAYOUT ----------------

main_frame = tk.Frame(root, bg="#f8fafc")
main_frame.pack(pady=20)


# ---------------- ACTIVITY LOG PANEL ----------------

activity_frame = tk.LabelFrame(
    main_frame,
    text=" System Activity Log ",
    font=("Segoe UI", 10),
    bg="white",
    padx=10,
    pady=10
)
activity_frame.grid(row=0, column=1, padx=30)

activity_text = tk.Text(
    activity_frame,
    width=70,
    height=25,
    font=("Consolas", 9),
    bg="#f1f5f9",
    fg="#0f172a",
    relief="flat"
)
activity_text.pack()


def log_activity(message):
    timestamp = time.strftime("%H:%M:%S")
    activity_text.insert(tk.END, f"[{timestamp}] {message}\n")
    activity_text.see(tk.END)


# ---------------- PROGRESS & LOADING ----------------

progress = ttk.Progressbar(root, orient="horizontal", length=900, mode="determinate")
progress.pack(pady=10)

loading = ttk.Progressbar(root, orient="horizontal", length=900, mode="indeterminate")
loading.pack(pady=5)


def start_loading():
    loading.start(10)


def stop_loading():
    loading.stop()


def simulate_progress():
    progress["value"] = 0
    for i in range(0, 101, 5):
        progress["value"] = i
        root.update_idletasks()
        time.sleep(0.02)


# ---------------- BUTTON PANEL ----------------

button_frame = tk.LabelFrame(
    main_frame,
    text=" Control Panel ",
    font=("Segoe UI", 10),
    bg="white",
    padx=20,
    pady=20
)
button_frame.grid(row=0, column=0)

btn_style = {
    "font": ("Segoe UI", 10),
    "width": 28,
    "height": 2,
    "bg": "#e2e8f0",
    "fg": "#1e293b",
    "relief": "flat"
}


# ---------------- SYSTEM FUNCTIONS ----------------

def generate_logs():
    start_loading()
    log_activity("Generating simulated attack logs...")
    simulate_progress()
    attack_simulator.generate_logs()
    stop_loading()
    log_activity("Simulated logs generated")
    set_status_secure()


def run_detection():
    start_loading()
    log_activity("Running detection engine on simulated logs...")
    simulate_progress()
    detection_engine.detect_attacks()
    stop_loading()
    log_activity("Threat patterns analyzed")
    set_status_threat()


def run_forensics():
    start_loading()
    log_activity("Performing forensic analysis...")
    simulate_progress()
    forensics.forensic_analysis()
    stop_loading()
    log_activity("Digital evidence validated")


def generate_report():
    start_loading()
    log_activity("Generating incident response report...")
    simulate_progress()
    report_generator.generate_report()
    stop_loading()
    log_activity("Incident report generated")


def run_complete():
    start_loading()
    log_activity("Executing full security lifecycle...")
    simulate_progress()
    attack_simulator.generate_logs()
    detection_engine.detect_attacks()
    forensics.forensic_analysis()
    report_generator.generate_report()
    stop_loading()
    log_activity("Full security cycle completed")
    set_status_threat()


def analyze_real_logs():
    start_loading()
    log_activity("Analyzing real Apache logs...")
    simulate_progress()
    real_log_detector.analyze_real_logs()
    stop_loading()
    log_activity("Real log analysis completed")
    set_status_threat()

def clear_activity():
    activity_text.delete("1.0", tk.END)
    log_activity("Activity log cleared")
    tk.Button(button_frame, text="Clear Activity Log", command=clear_activity, **btn_style).pack(pady=5)
   


def exit_system():
    root.destroy()


# ---------------- BUTTONS ----------------

tk.Button(button_frame, text="Generate Simulated Logs", command=generate_logs, **btn_style).pack(pady=5)
tk.Button(button_frame, text="Run Detection (Simulated)", command=run_detection, **btn_style).pack(pady=5)
tk.Button(button_frame, text="Perform Forensic Analysis", command=run_forensics, **btn_style).pack(pady=5)
tk.Button(button_frame, text="Generate Incident Report", command=generate_report, **btn_style).pack(pady=5)
tk.Button(button_frame, text="Run Complete System", command=run_complete, **btn_style).pack(pady=10)
tk.Button(button_frame, text="Analyze Real Apache Logs", command=analyze_real_logs, **btn_style).pack(pady=5)
tk.Button(button_frame, text="Exit", command=exit_system, **btn_style).pack(pady=5)


root.mainloop()



