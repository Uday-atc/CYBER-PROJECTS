"""
Security Log Analyzer - log reading and report generation logic.

This file does the "thinking" part of the project:
- read a log file
- find failed login attempts
- count entries
- calculate risk level
- build a report
"""

from datetime import datetime


FAILED_LOGIN_KEYWORDS = [
    "failed login",
    "login failed",
    "authentication failed",
]


def read_log_file(file_path):
    """
    Read every line from the selected log file.

    The function returns a list of lines.
    Each line is one log entry.
    """
    with open(file_path, "r", encoding="utf-8") as log_file:
        return log_file.readlines()


def find_failed_logins(log_entries):
    """
    Search the log entries for failed login messages.

    The search is case-insensitive, so "FAILED LOGIN" and
    "failed login" are both detected.
    """
    failed_entries = []

    for entry in log_entries:
        lower_entry = entry.lower()

        for keyword in FAILED_LOGIN_KEYWORDS:
            if keyword in lower_entry:
                failed_entries.append(entry.strip())
                break

    return failed_entries


def calculate_risk_level(failed_login_count):
    """
    Decide the risk level based on the number of failed logins.
    """
    if failed_login_count <= 5:
        return "Low"

    if failed_login_count <= 15:
        return "Medium"

    return "High"


def analyze_log_file(file_path):
    """
    Run the full analysis process for one log file.

    This returns a dictionary, which is a simple way to group
    related information together.
    """
    log_entries = read_log_file(file_path)
    failed_entries = find_failed_logins(log_entries)
    failed_login_count = len(failed_entries)
    risk_level = calculate_risk_level(failed_login_count)

    return {
        "file_path": file_path,
        "total_entries": len(log_entries),
        "failed_login_count": failed_login_count,
        "failed_entries": failed_entries,
        "risk_level": risk_level,
    }


def create_report(analysis_result):
    """
    Create the text that will appear in report.txt.
    """
    report_lines = [
        "Security Log Analyzer Report",
        "=" * 30,
        f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Log file: {analysis_result['file_path']}",
        "",
        f"Total log entries: {analysis_result['total_entries']}",
        f"Failed login attempts: {analysis_result['failed_login_count']}",
        f"Risk level: {analysis_result['risk_level']}",
        "",
        "Failed Login Entries",
        "-" * 20,
    ]

    if analysis_result["failed_entries"]:
        for number, entry in enumerate(analysis_result["failed_entries"], start=1):
            report_lines.append(f"{number}. {entry}")
    else:
        report_lines.append("No failed login entries found.")

    return "\n".join(report_lines)


def save_report(report_text, output_path="report.txt"):
    """
    Save the report text into a file.
    """
    with open(output_path, "w", encoding="utf-8") as report_file:
        report_file.write(report_text)
