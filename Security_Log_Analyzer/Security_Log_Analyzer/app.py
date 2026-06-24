"""
Security Log Analyzer - GUI application.

Run this file to start the program:

python app.py
"""

import tkinter as tk
from tkinter import filedialog, messagebox

from analyzer import analyze_log_file, create_report, save_report


class SecurityLogAnalyzerApp:
    """
    This class creates and controls the app window.
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Security Log Analyzer")
        self.root.geometry("900x650")
        self.root.minsize(760, 560)
        self.root.configure(bg="#f4f6f8")

        self.selected_file_path = ""

        self.create_widgets()

    def create_widgets(self):
        """
        Create all buttons, labels, and text boxes in the window.
        """
        header_frame = tk.Frame(self.root, bg="#1f2937", padx=20, pady=18)
        header_frame.pack(fill="x")

        title_label = tk.Label(
            header_frame,
            text="Security Log Analyzer",
            bg="#1f2937",
            fg="white",
            font=("Segoe UI", 22, "bold"),
        )
        title_label.pack(anchor="w")

        subtitle_label = tk.Label(
            header_frame,
            text="Detect failed login attempts and generate a security report",
            bg="#1f2937",
            fg="#d1d5db",
            font=("Segoe UI", 11),
        )
        subtitle_label.pack(anchor="w", pady=(4, 0))

        controls_frame = tk.Frame(self.root, bg="#f4f6f8", padx=20, pady=16)
        controls_frame.pack(fill="x")

        self.file_label = tk.Label(
            controls_frame,
            text="No log file selected",
            bg="#f4f6f8",
            fg="#374151",
            font=("Segoe UI", 10),
            anchor="w",
        )
        self.file_label.pack(fill="x", pady=(0, 10))

        button_frame = tk.Frame(controls_frame, bg="#f4f6f8")
        button_frame.pack(fill="x")

        select_button = tk.Button(
            button_frame,
            text="Select Log File",
            command=self.select_file,
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=8,
            relief="flat",
            cursor="hand2",
        )
        select_button.pack(side="left")

        analyze_button = tk.Button(
            button_frame,
            text="Analyze and Save Report",
            command=self.analyze_selected_file,
            bg="#059669",
            fg="white",
            activebackground="#047857",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=8,
            relief="flat",
            cursor="hand2",
        )
        analyze_button.pack(side="left", padx=(10, 0))

        summary_frame = tk.Frame(self.root, bg="#f4f6f8", padx=20)
        summary_frame.pack(fill="x")

        self.total_entries_label = self.create_summary_label(
            summary_frame, "Total Entries", "0"
        )
        self.failed_login_label = self.create_summary_label(
            summary_frame, "Failed Logins", "0"
        )
        self.risk_level_label = self.create_summary_label(
            summary_frame, "Risk Level", "Not analyzed"
        )

        results_frame = tk.Frame(self.root, bg="#f4f6f8", padx=20, pady=16)
        results_frame.pack(fill="both", expand=True)

        results_label = tk.Label(
            results_frame,
            text="Failed Login Entries",
            bg="#f4f6f8",
            fg="#111827",
            font=("Segoe UI", 13, "bold"),
            anchor="w",
        )
        results_label.pack(fill="x", pady=(0, 8))

        text_frame = tk.Frame(results_frame, bg="#d1d5db", padx=1, pady=1)
        text_frame.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")

        self.results_text = tk.Text(
            text_frame,
            wrap="word",
            yscrollcommand=scrollbar.set,
            bg="white",
            fg="#111827",
            font=("Consolas", 10),
            padx=12,
            pady=12,
            relief="flat",
        )
        self.results_text.pack(fill="both", expand=True)
        scrollbar.config(command=self.results_text.yview)

        self.show_message("Select a .txt log file to begin.")

    def create_summary_label(self, parent, title, value):
        """
        Create one summary box for totals and risk level.
        """
        box = tk.Frame(parent, bg="white", padx=14, pady=12, highlightthickness=1)
        box.configure(highlightbackground="#e5e7eb")
        box.pack(side="left", fill="x", expand=True, padx=(0, 10))

        title_label = tk.Label(
            box,
            text=title,
            bg="white",
            fg="#6b7280",
            font=("Segoe UI", 9, "bold"),
        )
        title_label.pack(anchor="w")

        value_label = tk.Label(
            box,
            text=value,
            bg="white",
            fg="#111827",
            font=("Segoe UI", 18, "bold"),
        )
        value_label.pack(anchor="w", pady=(3, 0))

        return value_label

    def select_file(self):
        """
        Open a file picker so the user can choose a .txt log file.
        """
        file_path = filedialog.askopenfilename(
            title="Select a log file",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        )

        if file_path:
            self.selected_file_path = file_path
            self.file_label.config(text=f"Selected file: {file_path}")
            self.show_message("File selected. Click 'Analyze and Save Report'.")

    def analyze_selected_file(self):
        """
        Analyze the selected log file and save report.txt.
        """
        if not self.selected_file_path:
            messagebox.showwarning("No File Selected", "Please select a log file first.")
            return

        try:
            analysis_result = analyze_log_file(self.selected_file_path)
            report_text = create_report(analysis_result)
            save_report(report_text, "report.txt")

            self.update_summary(analysis_result)
            self.display_failed_entries(analysis_result["failed_entries"])

            messagebox.showinfo(
                "Report Saved",
                "Analysis complete. The report was saved as report.txt.",
            )

        except UnicodeDecodeError:
            messagebox.showerror(
                "File Error",
                "The selected file could not be read as normal text. Try another .txt file.",
            )
        except FileNotFoundError:
            messagebox.showerror(
                "File Error",
                "The selected file could not be found. Please select it again.",
            )
        except PermissionError:
            messagebox.showerror(
                "Permission Error",
                "Python does not have permission to read this file. Try moving it to your project folder.",
            )

    def update_summary(self, analysis_result):
        """
        Update the three summary boxes after analysis.
        """
        self.total_entries_label.config(text=str(analysis_result["total_entries"]))
        self.failed_login_label.config(text=str(analysis_result["failed_login_count"]))
        self.risk_level_label.config(text=analysis_result["risk_level"])

        risk_colors = {
            "Low": "#059669",
            "Medium": "#d97706",
            "High": "#dc2626",
        }
        self.risk_level_label.config(
            fg=risk_colors.get(analysis_result["risk_level"], "#111827")
        )

    def display_failed_entries(self, failed_entries):
        """
        Show failed login entries in the large text box.
        """
        self.results_text.config(state="normal")
        self.results_text.delete("1.0", tk.END)

        if failed_entries:
            for number, entry in enumerate(failed_entries, start=1):
                self.results_text.insert(tk.END, f"{number}. {entry}\n")
        else:
            self.results_text.insert(tk.END, "No failed login entries found.")

        self.results_text.config(state="disabled")

    def show_message(self, message):
        """
        Show a simple message in the results box.
        """
        self.results_text.config(state="normal")
        self.results_text.delete("1.0", tk.END)
        self.results_text.insert(tk.END, message)
        self.results_text.config(state="disabled")


if __name__ == "__main__":
    window = tk.Tk()
    app = SecurityLogAnalyzerApp(window)
    window.mainloop()
