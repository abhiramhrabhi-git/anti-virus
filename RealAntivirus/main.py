import tkinter as tk
from tkinter import filedialog, messagebox
from scanner import scan_directory
from quarantine import quarantine_files
import os

def start_scan():
    folder = filedialog.askdirectory()
    if folder:
        result_label.config(text="Scanning...")
        app.update()
        infected = scan_directory(folder)
        if infected:
            quarantine_files(infected)
            messagebox.showwarning("Threats Found", f"{len(infected)} infected files moved to quarantine.")
        else:
            messagebox.showinfo("Clean", "No infected files found.")
        result_label.config(text="Scan complete.")

app = tk.Tk()
app.title("Real Antivirus")
app.geometry("400x250")
app.resizable(False, False)

# Optional: Add icon if available
icon_path = os.path.join("assets", "icon.ico")
if os.path.exists(icon_path):
    app.iconbitmap(icon_path)

tk.Label(app, text="Real Antivirus", font=("Helvetica", 16, "bold")).pack(pady=10)
tk.Label(app, text="Select a folder to scan for threats").pack()

tk.Button(app, text="Scan Folder", font=("Arial", 12), bg="#4CAF50", fg="white", command=start_scan).pack(pady=20)

result_label = tk.Label(app, text="", fg="blue")
result_label.pack()

tk.Label(app, text="Developed for Advanced OS - LA2", font=("Arial", 8)).pack(side="bottom", pady=10)

app.mainloop()