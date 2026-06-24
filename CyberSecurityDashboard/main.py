import os
import hashlib
import platform
import datetime
import time
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from threading import Thread

# Try importing ReportLab for professional PDF generation.
# If not installed, it falls back gracefully without crashing.
try:
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib import colors
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False


class SecurityDashboardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("NEXUS GUARD - Cyber Security Automation Platform")
        self.root.geometry("1000x650")
        self.root.configure(bg="#0F172A") # Deep dark slate color for cyber theme

        # --- Application Variables ---
        self.selected_folder = tk.StringVar(value="No folder selected")
        self.is_scanning = False
        
        # Dashboard Statistics Variables
        self.stat_scanned = tk.IntVar(value=0)
        self.stat_suspicious = tk.IntVar(value=0)
        self.stat_modified = tk.IntVar(value=0)
        self.stat_alerts = tk.IntVar(value=0)
        
        # Database mock to simulate File Integrity Monitoring (FIM)
        # In a real app, this would be saved to a database file.
        self.file_hashes_db = {} 

        # Setup custom styles for standard Tkinter widgets
        self.setup_styles()
        
        # Build the Visual layout
        self.create_layout()

    def setup_styles(self):
        """Configures a modern, high-contrast dark cyber theme using Tkinter ttk."""
        style = ttk.Style()
        style.theme_use("clam")

        # Configure common widget aspects
        style.configure(".", background="#0F172A", foreground="#E2E8F0")
        
        # Progress Bar Styling (Neon Green look)
        style.configure("TProgressbar", thickness=15, troughcolor="#1E293B", background="#10B981")
        
        # Custom styles for text frames
        style.configure("Card.TFrame", background="#1E293B", relief="flat")

    def create_layout(self):
        """Creates the entire UI grid and structural components."""
        
        # ==================== HEADER AREA ====================
        header_frame = tk.Frame(self.root, bg="#1E293B", height=70)
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        # Cyber security themed logo/title text
        logo_label = tk.Label(header_frame, text="⚡ NEXUS GUARD", font=("Courier New", 20, "bold"), fg="#10B981", bg="#1E293B")
        logo_label.pack(side="left", padx=20, pady=15)

        subtitle_label = tk.Label(header_frame, text="SEC-AUTOMATION v1.0.0", font=("Arial", 10, "italic"), fg="#94A3B8", bg="#1E293B")
        subtitle_label.pack(side="left", pady=23)
        
        time_label = tk.Label(header_frame, text=datetime.datetime.now().strftime("%Y-%m-%d"), font=("Arial", 11), fg="#94A3B8", bg="#1E293B")
        time_label.pack(side="right", padx=20, pady=20)

        # ==================== MAIN CONTENT BODY ====================
        main_container = tk.Frame(self.root, bg="#0F172A")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Left Column (Controls & System Specs)
        left_column = tk.Frame(main_container, bg="#0F172A", width=350)
        left_column.pack(side="left", fill="both", expand=False, padx=10)
        left_column.pack_propagate(False)

        # Right Column (Statistics Dashboard & Log Output Terminal)
        right_column = tk.Frame(main_container, bg="#0F172A")
        right_column.pack(side="right", fill="both", expand=True)

        # ==================== LEFT COLUMN WIDGETS ====================
        # Target Selection Section
        target_box = tk.LabelFrame(left_column, text=" Target Selection ", font=("Arial", 10, "bold"), fg="#38BDF8", bg="#1E293B", bd=1, relief="solid", padx=10, pady=10)
        target_box.pack(fill="x", pady=(0, 15))

        folder_lbl = tk.Label(target_box, textvariable=self.selected_folder, font=("Arial", 9), fg="#94A3B8", bg="#1E293B", wraplength=300, justify="left")
        folder_lbl.pack(anchor="w", pady=(0, 10))

        browse_btn = tk.Button(target_box, text="SELECT TARGET FOLDER", font=("Arial", 9, "bold"), bg="#38BDF8", fg="#0F172A", activebackground="#0EA5E9", command=self.browse_folder, bd=0, cursor="hand2", padx=10, pady=5)
        browse_btn.pack(fill="x")

        # Engine Operations Section
        ops_box = tk.LabelFrame(left_column, text=" Automation Controls ", font=("Arial", 10, "bold"), fg="#38BDF8", bg="#1E293B", bd=1, relief="solid", padx=10, pady=10)
        ops_box.pack(fill="x", pady=(0, 15))

        self.start_btn = tk.Button(ops_box, text="▶ START MONITORING SCAN", font=("Arial", 10, "bold"), bg="#10B981", fg="#FFFFFF", activebackground="#059669", command=self.start_scan_thread, bd=0, cursor="hand2", pady=8)
        self.start_btn.pack(fill="x", pady=5)

        self.stop_btn = tk.Button(ops_box, text="■ STOP ENGINE", font=("Arial", 10, "bold"), bg="#EF4444", fg="#FFFFFF", activebackground="#DC2626", command=self.stop_scan, bd=0, cursor="hand2", state="disabled", pady=8)
        self.stop_btn.pack(fill="x", pady=5)

        self.report_btn = tk.Button(ops_box, text="💾 EXPORT SECURITY REPORT", font=("Arial", 10, "bold"), bg="#6366F1", fg="#FFFFFF", activebackground="#4F46E5", command=self.generate_reports, bd=0, cursor="hand2", pady=8)
        self.report_btn.pack(fill="x", pady=5)

        # System Information Specs Box
        sys_box = tk.LabelFrame(left_column, text=" Host System Profile ", font=("Arial", 10, "bold"), fg="#38BDF8", bg="#1E293B", bd=1, relief="solid", padx=10, pady=10)
        sys_box.pack(fill="both", expand=True)

        sys_info = f"OS: {platform.system()} {platform.release()}\nArchitecture: {platform.machine()}\nNode Name: {platform.node()}\nProcessor: {platform.processor()[:30]}..."
        sys_lbl = tk.Label(sys_box, text=sys_info, font=("Consolas", 9), fg="#94A3B8", bg="#1E293B", justify="left", anchor="nw")
        sys_lbl.pack(fill="both", expand=True)

        # ==================== RIGHT COLUMN WIDGETS ====================
        # Counter Metric Dashboard (Grid Layout)
        stats_frame = tk.Frame(right_column, bg="#0F172A")
        stats_frame.pack(fill="x", pady=(0, 15))

        self.create_stat_card(stats_frame, 0, 0, "TOTAL SCANNED", self.stat_scanned, "#38BDF8")
        self.create_stat_card(stats_frame, 0, 1, "SUSPICIOUS FILES", self.stat_suspicious, "#F59E0B")
        self.create_stat_card(stats_frame, 0, 2, "MODIFIED (FIM)", self.stat_modified, "#EC4899")
        self.create_stat_card(stats_frame, 0, 3, "TOTAL ALERTS", self.stat_alerts, "#EF4444")
        
        stats_frame.columnconfigure((0, 1, 2, 3), weight=1)

        # Progress / Loading bar area
        self.progress_bar = ttk.Progressbar(right_column, orient="horizontal", mode="determinate", style="TProgressbar")
        self.progress_bar.pack(fill="x", pady=(0, 10))

        # Real-time Terminal Log Console Display
        terminal_box = tk.LabelFrame(right_column, text=" Real-Time Security Event Stream ", font=("Arial", 10, "bold"), fg="#38BDF8", bg="#1E293B", bd=1, relief="solid")
        terminal_box.pack(fill="both", expand=True)

        self.terminal_text = tk.Text(terminal_box, bg="#090D16", fg="#10B981", insertbackground="white", font=("Consolas", 10), state="disabled", relief="flat")
        self.terminal_text.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Add basic scrollbar to terminal output
        scrollbar = ttk.Scrollbar(self.terminal_text, command=self.terminal_text.yview)
        scrollbar.pack(side="right", fill="y")
        self.terminal_text.configure(yscrollcommand=scrollbar.set)

        # Print initial welcoming line
        self.log_to_terminal("SYSTEM: Nexus Guard Engine initialized. Waiting for user to select target framework location...")

    def create_stat_card(self, parent, row, col, title, text_var, color):
        """Helper to build uniform dashboard statistic tiles quickly."""
        card = tk.Frame(parent, bg="#1E293B", bd=1, relief="solid", highlightbackground="#334155")
        card.grid(row=row, column=col, padx=5, sticky="nsew")
        
        lbl_title = tk.Label(card, text=title, font=("Arial", 8, "bold"), fg="#94A3B8", bg="#1E293B")
        lbl_title.pack(pady=(10, 2))
        
        lbl_num = tk.Label(card, textvariable=text_var, font=("Impact", 22), fg=color, bg="#1E293B")
        lbl_num.pack(pady=(0, 10))

    # ==================== ENGINE UTILITY LOGIC ====================
    def log_to_terminal(self, message):
        """Safely inserts text into the read-only visual log terminal."""
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        formatted_message = f"[{timestamp}] {message}\n"
        self.terminal_text.config(state="normal")
        self.terminal_text.insert(tk.END, formatted_message)
        self.terminal_text.see(tk.END) # Auto scrolls down
        self.terminal_text.config(state="disabled")

    def browse_folder(self):
        """Triggers system path explorer to pick target monitoring directories."""
        chosen = filedialog.askdirectory()
        if chosen:
            self.selected_folder.set(chosen)
            self.log_to_terminal(f"TARGET changed to: {chosen}")

    def start_scan_thread(self):
        """Runs the monitoring task in a thread to keep the window responsive."""
        path = self.selected_folder.get()
        if path == "No folder selected" or not os.path.exists(path):
            messagebox.showwarning("Target Missing", "Please select an actual folder directory first before initiating scan operations.")
            return

        self.is_scanning = True
        self.start_btn.config(state="disabled", bg="#065F46")
        self.stop_btn.config(state="normal", bg="#EF4444")
        
        # Reset current stat values back to 0 for a fresh loop
        self.stat_scanned.set(0)
        self.stat_suspicious.set(0)
        self.stat_modified.set(0)
        self.stat_alerts.set(0)
        
        # Start scanning in background
        self.scan_thread = Thread(target=self.execute_security_scan, args=(path,), daemon=True)
        self.scan_thread.start()

    def stop_scan(self):
        """Signals active loops to stop running."""
        if self.is_scanning:
            self.is_scanning = False
            self.log_to_terminal("WARNING: Abort command registered. Winding down scanning tasks...")

    def calculate_sha256(self, filepath):
        """Standard chunked method to get file hashes without system memory choking."""
        hasher = hashlib.sha256()
        try:
            with open(filepath, 'rb') as f:
                while chunk := f.read(8192):
                    hasher.update(chunk)
            return hasher.hexdigest()
        except Exception:
            return None

    def execute_security_scan(self, target_dir):
        """The core automation scanning logic loop."""
        self.log_to_terminal("ENGINE: Launching active security verification modules...")
        
        # Discover all child files in target path
        all_files = []
        for root_path, _, files in os.walk(target_dir):
            for file in files:
                all_files.append(os.path.join(root_path, file))

        total_discovered = len(all_files)
        if total_discovered == 0:
            self.log_to_terminal("SYSTEM: Target folder is entirely empty. Nothing to verify.")
            self.reset_ui_buttons()
            return

        # Malicious extensions often hidden in safe document directories
        danger_extensions = ('.exe', '.bat', '.sh', '.cmd', '.vbs', '.scr')
        
        # Mock logs string match demo test
        suspicious_log_keywords = ["failed password", "error code 403", "unauthorized access", "root login attempt"]

        for index, filepath in enumerate(all_files):
            if not self.is_scanning:
                break
            
            # Update the progress bar visually
            percent_done = int(((index + 1) / total_discovered) * 100)
            self.progress_bar['value'] = percent_done
            self.root.update_idletasks()

            filename = os.path.basename(filepath)
            self.log_to_terminal(f"Inspecting file item: {filename}")
            self.stat_scanned.set(self.stat_scanned.get() + 1)

            # --- Module 1: Suspicious File Extension Checker ---
            if filename.lower().endswith(danger_extensions):
                self.stat_suspicious.set(self.stat_suspicious.get() + 1)
                self.stat_alerts.set(self.stat_alerts.get() + 1)
                self.log_to_terminal(f"ALERT [SUSPICIOUS EXTENSION]: Executable element discovered inside target workspace path -> {filename}")

            # --- Module 2: File Integrity Monitoring (FIM) ---
            current_hash = self.calculate_sha256(filepath)
            if current_hash:
                if filepath in self.file_hashes_db:
                    if self.file_hashes_db[filepath] != current_hash:
                        self.stat_modified.set(self.stat_modified.get() + 1)
                        self.stat_alerts.set(self.stat_alerts.get() + 1)
                        self.log_to_terminal(f"CRITICAL [FIM]: File content manipulation detected! Integrity altered -> {filename}")
                # Save hash to database state
                self.file_hashes_db[filepath] = current_hash

            # --- Module 3: Security Log Threat Intel Scans ---
            if filename.lower().endswith(('.log', '.txt')):
                try:
                    with open(filepath, 'r', errors='ignore') as f:
                        log_lines = f.readlines()
                        for line_num, line in enumerate(log_lines, start=1):
                            for keyword in suspicious_log_keywords:
                                if keyword in line.lower():
                                    self.stat_alerts.set(self.stat_alerts.get() + 1)
                                    self.log_to_terminal(f"ALERT [LOG THREAT]: Found keyword '{keyword.upper()}' inside log file {filename} at Line {line_num}")
                except Exception:
                    pass

            # Artificially delay slightly to let the user see the real-time scanning happen
            time.sleep(0.1)

        self.log_to_terminal("ENGINE: Automated tasks run execution completed successfully.")
        self.reset_ui_buttons()

    def reset_ui_buttons(self):
        """Restores dashboard toggles to standby states."""
        self.is_scanning = False
        self.start_btn.config(state="normal", bg="#10B981")
        self.stop_btn.config(state="disabled", bg="#64748B")
        self.progress_bar['value'] = 0

    # ==================== REPORT GENERATION LOGIC ====================
    def generate_reports(self):
        """Saves current engine metrics into structured TXT and PDF documents."""
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        txt_filename = f"Security_Report_{timestamp}.txt"
        pdf_filename = f"Security_Report_{timestamp}.pdf"

        # Content compiling string
        report_content = (
            f"==================================================\n"
            f"          NEXUS GUARD COMPLIANCE AUDIT REPORT     \n"
            f"==================================================\n"
            f"Generated On: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"Platform Host Node: {platform.node()} ({platform.system()})\n"
            f"Target Audited Scope: {self.selected_folder.get()}\n"
            f"--------------------------------------------------\n"
            f"SUMMARY OF SEC-METRICS METERS:\n"
            f"  [*] Files Audited Quantities   : {self.stat_scanned.get()}\n"
            f"  [*] Suspicious Flag Signatures : {self.stat_suspicious.get()}\n"
            f"  [*] Integrity Fail Events (FIM): {self.stat_modified.get()}\n"
            f"  [*] Aggregate Engine Alerts    : {self.stat_alerts.get()}\n"
            f"==================================================\n"
            f"Report generated automatically by Nexus Guard Security Framework.\n"
        )

        # 1. Output Plain Text format file wrapper
        try:
            with open(txt_filename, "w") as f:
                f.write(report_content)
            txt_msg = f"Plaintext Report saved as: {txt_filename}"
        except Exception as e:
            txt_msg = f"Failed writing TXT asset file mapping: {str(e)}"

        # 2. Output Professional PDF File Generation Layout
        if REPORTLAB_AVAILABLE:
            try:
                doc = SimpleDocTemplate(pdf_filename, pagesize=letter)
                styles = getSampleStyleSheet()
                
                # Custom Styles for dark professional look
                title_style = ParagraphStyle(
                    'ReportTitle',
                    parent=styles['Heading1'],
                    fontSize=22,
                    textColor=colors.HexColor("#0F172A"),
                    spaceAfter=15
                )
                body_style = ParagraphStyle(
                    'ReportBody',
                    parent=styles['Normal'],
                    fontSize=11,
                    spaceAfter=10,
                    leading=14
                )

                story = []
                story.append(Paragraph("NEXUS GUARD SEC-AUDIT COMPLIANCE REPORT", title_style))
                story.append(Spacer(1, 10))
                story.append(Paragraph(f"<b>Generated On:</b> {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", body_style))
                story.append(Paragraph(f"<b>Target Path Audited:</b> {self.selected_folder.get()}", body_style))
                story.append(Spacer(1, 15))

                # Create structured summary metrics data table grid inside PDF
                table_data = [
                    [Paragraph("<b>Security Metric Category</b>", body_style), Paragraph("<b>Counted Event Metric Value</b>", body_style)],
                    ["Files Audited Items", str(self.stat_scanned.get())],
                    ["Suspicious Extension Violations", str(self.stat_suspicious.get())],
                    ["FIM Integrity Variance Failures", str(self.stat_modified.get())],
                    ["Total Security System Alerts Triggered", str(self.stat_alerts.get())]
                ]
                
                metric_table = Table(table_data, colWidths=[250, 200])
                metric_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (1, 0), colors.HexColor("#1E293B")),
                    ('TEXTCOLOR', (0, 0), (1, 0), colors.whitesmoke),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
                    ('GRID', (0, 0), (-1, -1), 1, colors.HexColor("#CBD5E1")),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor("#F8FAFC")),
                    ('TOPPADDING', (0, 0), (-1, -1), 6),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ]))
                
                story.append(metric_table)
                doc.build(story)
                pdf_msg = f"\nPDF Report compiled successfully as: {pdf_filename}"
            except Exception as e:
                pdf_msg = f"\nFailed compiling PDF structure: {str(e)}"
        else:
            pdf_msg = "\nNote: PDF compilation skipped. To unlock PDFs, install via terminal: pip install reportlab"

        # Show final popup telling user it worked!
        messagebox.showinfo("Export Automation Finished", f"{txt_msg}{pdf_msg}")
        self.log_to_terminal(f"SYSTEM REPORT: Files written to native directory maps.")


# ==================== MAIN LAUNCH CODE EXECUTION POINT ====================
if __name__ == "__main__":
    # Initialize the Tkinter operating window base
    window_root = tk.Tk()
    
    # Run the structural initialization parameters logic inside class container
    app_engine = SecurityDashboardApp(window_root)
    
    # Execute structural looping processing blocks to show screen active state
    window_root.mainloop()