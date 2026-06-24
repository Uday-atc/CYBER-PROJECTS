# Security Log Analyzer

Security Log Analyzer is a beginner-friendly Python project with a graphical window. It lets you select a `.txt` log file, finds failed login attempts, calculates a risk level, and saves a report as `report.txt`.

## Folder Structure

```text
Security_Log_Analyzer/
├── app.py
├── analyzer.py
├── requirements.txt
├── sample_log.txt
└── README.md
```

## What Each File Does

`app.py`

This is the main file you run. It creates the professional GUI window using Tkinter.

`analyzer.py`

This contains the log analysis code. It reads the log file, finds failed logins, counts entries, calculates the risk level, creates the report text, and saves the report.

`requirements.txt`

This lists required libraries. This project uses Tkinter, which is already included with most Python installations, so there are no extra libraries to install.

`sample_log.txt`

This is a sample log file you can use to test the app.

`README.md`

This guide explains how to set up and run the project.

## How To Install Python

1. Open your web browser.
2. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/).
3. Click the yellow button to download Python.
4. Open the downloaded installer.
5. Important: tick the checkbox that says `Add python.exe to PATH`.
6. Click `Install Now`.
7. Wait for the installation to finish.

To check Python installed correctly:

1. Open Command Prompt.
2. Type:

```bash
python --version
```

You should see something like:

```text
Python 3.12.5
```

The exact number can be different. That is okay.

## How To Install VS Code

1. Open your web browser.
2. Go to [https://code.visualstudio.com/](https://code.visualstudio.com/).
3. Click `Download`.
4. Open the installer.
5. Click through the setup steps.
6. Open VS Code after installation.

## How To Open This Project In VS Code

1. Open VS Code.
2. Click `File`.
3. Click `Open Folder`.
4. Select the folder named `Security_Log_Analyzer`.
5. Click `Select Folder`.

## How To Install Required Libraries

This project does not need extra libraries.

Still, it is good practice to run this command from the project folder:

```bash
pip install -r requirements.txt
```

It should finish quickly because there is nothing extra to install.

## How To Run The Project

1. Open the project folder in VS Code.
2. Open the file `app.py`.
3. Open the VS Code terminal:
   - Click `Terminal`
   - Click `New Terminal`
4. Type:

```bash
python app.py
```

5. Press Enter.
6. The app window will open.
7. Click `Select Log File`.
8. Choose `sample_log.txt`.
9. Click `Analyze and Save Report`.
10. A file named `report.txt` will be created in the project folder.

## Risk Level Rules

```text
Low: 0 to 5 failed logins
Medium: 6 to 15 failed logins
High: 16 or more failed logins
```

## What The App Detects

The app searches each line for these phrases:

```text
failed login
login failed
authentication failed
```

The search is not affected by capital letters. For example, `Failed Login`, `FAILED LOGIN`, and `failed login` are all detected.

## Step-By-Step Code Explanation

### analyzer.py

```python
FAILED_LOGIN_KEYWORDS = [
    "failed login",
    "login failed",
    "authentication failed",
]
```

This list stores the phrases the program searches for in the log file.

```python
def read_log_file(file_path):
    with open(file_path, "r", encoding="utf-8") as log_file:
        return log_file.readlines()
```

This function opens the selected text file and reads every line. Each line becomes one log entry.

```python
def find_failed_logins(log_entries):
```

This function looks through every log entry and checks if it contains one of the failed login phrases.

```python
lower_entry = entry.lower()
```

This changes the line to lowercase so the search works even if the log has capital letters.

```python
if keyword in lower_entry:
```

This checks if a failed login phrase appears inside the current log line.

```python
failed_entries.append(entry.strip())
```

This saves the failed login line. `strip()` removes extra blank space at the beginning or end.

```python
def calculate_risk_level(failed_login_count):
```

This function decides whether the risk is Low, Medium, or High.

```python
def analyze_log_file(file_path):
```

This function runs the full analysis process:

1. Reads the file.
2. Finds failed login entries.
3. Counts failed logins.
4. Calculates risk level.
5. Returns all results.

```python
def create_report(analysis_result):
```

This function creates the text that goes inside `report.txt`.

```python
def save_report(report_text, output_path="report.txt"):
```

This function saves the report to a file.

### app.py

```python
import tkinter as tk
from tkinter import filedialog, messagebox
```

These lines import Tkinter tools. Tkinter is used to create the GUI window, file picker, and popup messages.

```python
from analyzer import analyze_log_file, create_report, save_report
```

This imports the analysis functions from `analyzer.py`.

```python
class SecurityLogAnalyzerApp:
```

This class is the main app. It keeps the window, buttons, labels, and app actions organized.

```python
def __init__(self, root):
```

This runs when the app starts. It sets the window title, size, background color, and creates the screen.

```python
def create_widgets(self):
```

This creates everything visible in the app, such as labels, buttons, summary boxes, and the results area.

```python
def select_file(self):
```

This opens the file picker so you can choose a `.txt` log file.

```python
def analyze_selected_file(self):
```

This runs when you click `Analyze and Save Report`. It analyzes the selected file and saves `report.txt`.

```python
def update_summary(self, analysis_result):
```

This updates the summary boxes in the app after analysis.

```python
def display_failed_entries(self, failed_entries):
```

This shows all detected failed login lines in the large text box.

```python
if __name__ == "__main__":
```

This means "only start the app when this file is run directly."

## Common Errors And Fixes

### Error: python is not recognized

Python was not added to PATH.

Fix:

1. Reinstall Python.
2. Make sure you tick `Add python.exe to PATH`.

### Error: No module named tkinter

Your Python installation may be missing Tkinter.

Fix:

1. Install Python from [python.org](https://www.python.org/downloads/).
2. Reinstall using the normal Windows installer.

### Error: No file selected

You clicked analyze before selecting a file.

Fix:

1. Click `Select Log File`.
2. Choose a `.txt` file.
3. Click `Analyze and Save Report`.

### Error: File could not be read as normal text

The selected file may not be a plain text file.

Fix:

Use a `.txt` file such as `sample_log.txt`.

### report.txt is missing

The report is created only after you analyze a file.

Fix:

1. Select a log file.
2. Click `Analyze and Save Report`.
3. Look in the same folder as `app.py`.

## Final Project Setup Instructions

1. Install Python.
2. Install VS Code.
3. Open the `Security_Log_Analyzer` folder in VS Code.
4. Open the terminal in VS Code.
5. Run:

```bash
pip install -r requirements.txt
```

6. Run:

```bash
python app.py
```

7. Select `sample_log.txt`.
8. Click `Analyze and Save Report`.
9. Open `report.txt` to see the generated security report.
