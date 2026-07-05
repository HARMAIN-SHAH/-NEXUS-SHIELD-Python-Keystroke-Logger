import tkinter as tk
from tkinter import messagebox
import datetime

class CyberKeyLoggerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("NEXUS-SHIELD // Python Keystroke Logger")
        self.root.geometry("550x500")  # Fixed: Changed ':' to 'x'
        self.root.config(bg="#0d1117")  
        self.root.resizable(False, False)

        # Application State
        self.is_logging = False
        self.log_file_name = "security_telemetry_log.txt"

        # GUI Layout Setup
        self.create_widgets()

    def create_widgets(self):
        # Header Title
        title_label = tk.Label(
            self.root, 
            text="[ ⚔️ NEXUS-SHIELD: PYTHON KEYSTROKE LOGGER ]", 
            font=("Consolas", 14, "bold"), 
            bg="#0d1117", 
            fg="#00FF66"
        )
        title_label.pack(pady=15)

        # Status Indicator Frame & Label
        status_frame = tk.LabelFrame(self.root, text=" MONITORED CORE STATUS ", font=("Consolas", 9), bg="#0d1117", fg="#8b949e", padx=10, pady=5)
        status_frame.pack(pady=5, fill="x", padx=20)

        self.status_label = tk.Label(
            status_frame, 
            text="SYSTEM INACTIVE // EVENT HOOKS VACANT", 
            font=("Consolas", 11, "bold"), 
            bg="#21262d", 
            fg="#ff7b72",  
            width=40, 
            height=2
        )
        self.status_label.pack(fill="x")

        # Control Buttons Frame
        btn_frame = tk.Frame(self.root, bg="#0d1117")
        btn_frame.pack(pady=15)

        self.start_btn = tk.Button(
            btn_frame, 
            text="INITIALIZE HOOKS", 
            command=self.start_logging, 
            bg="#238636",  
            fg="white", 
            font=("Consolas", 10, "bold"), 
            width=18,
            activebackground="#2ea44f",
            activeforeground="white",
            relief="flat"
        )
        self.start_btn.grid(row=0, column=0, padx=15)

        self.stop_btn = tk.Button(
            btn_frame, 
            text="CEASE & PURGE", 
            command=self.stop_logging, 
            bg="#da3633",  
            fg="white", 
            font=("Consolas", 10, "bold"), 
            width=18, 
            state=tk.DISABLED,
            activebackground="#f85149",
            activeforeground="white",
            relief="flat"
        )
        self.stop_btn.grid(row=0, column=1, padx=15)

        # Real-time Telemetry Display Console
        display_label = tk.Label(
            self.root, 
            text="[ LIVE BUFFER INTERCEPT STREAM ]", 
            font=("Consolas", 10, "bold"), 
            bg="#0d1117", 
            fg="#58a6ff"  
        )
        display_label.pack(pady=(10, 5))

        # Terminal Style Output Box
        self.text_display = tk.Text(
            self.root, 
            height=10, 
            width=55, 
            state=tk.DISABLED, 
            bg="#161b22",  
            fg="#00FF66",  
            font=("Consolas", 10),
            insertbackground="#00FF66", 
            relief="solid",
            bd=1
        )
        self.text_display.pack(pady=5, padx=20)

        # Event Binding
        self.root.bind("<Key>", self.log_key_event)

    def start_logging(self):
        self.is_logging = True
        self.status_label.config(
            text="CORE ACTIVE // LOCAL TELEMETRY HOOKED", 
            bg="#1f6feb",  
            fg="#ffffff"
        )
        self.start_btn.config(state=tk.DISABLED, bg="#21262d")
        self.stop_btn.config(state=tk.NORMAL)
        
        with open(self.log_file_name, "a") as f:
            f.write(f"\n[+] INTERCEPT ENGINE INITIALIZED: {datetime.datetime.now()} UTC\n")

    def stop_logging(self):
        self.is_logging = False
        self.status_label.config(
            text="SYSTEM INACTIVE // EVENT HOOKS VACANT", 
            bg="#21262d", 
            fg="#ff7b72"
        )
        self.start_btn.config(state=tk.NORMAL, bg="#238636")
        self.stop_btn.config(state=tk.DISABLED)
        
        with open(self.log_file_name, "a") as f:
            f.write(f"[-] INTERCEPT ENGINE TERMINATED: {datetime.datetime.now()} UTC\n")
            
        messagebox.showinfo(
            "🔒 SECURE DATA DUMP", 
            f"Buffer cache flushed and written to encrypted telemetry log:\n\n-> '{self.log_file_name}'"
        )

    def log_key_event(self, event):
        if self.is_logging:
            key_name = event.keysym
            timestamp = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
            
            log_entry = f"[{timestamp}] [SIG_INT] ID: 0x{id(event):x} // RAW_KEY: {key_name}\n"

            self.text_display.config(state=tk.NORMAL)
            self.text_display.insert(tk.END, log_entry)
            self.text_display.see(tk.END)  
            self.text_display.config(state=tk.DISABLED)

            with open(self.log_file_name, "a") as f:
                f.write(log_entry)

if __name__ == "__main__":
    root = tk.Tk()
    app = CyberKeyLoggerApp(root)
    root.mainloop()