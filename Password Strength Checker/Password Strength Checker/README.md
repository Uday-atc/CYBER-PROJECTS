# Password Strength Checker

A complete beginner-friendly Python GUI project that checks whether a password is weak, medium, or strong.

The project uses **CustomTkinter**, which is a modern-looking version of Python's built-in Tkinter GUI library.

## Complete Folder Structure

```text
Password Strength Checker/
├── password_strength_checker.py
├── requirements.txt
└── README.md
```

## File Names

- `password_strength_checker.py` - the main Python program.
- `requirements.txt` - the required Python package list.
- `README.md` - this beginner guide.

## Required Python Packages

This project needs one external package:

```text
customtkinter==5.2.2
```

Python already includes the `re` library, so you do not install it separately.

## Why Each Library Is Used

### `re`

`re` means regular expressions.

It is used to search the password for patterns:

- uppercase letters
- lowercase letters
- numbers
- special symbols

Example:

```python
re.search(r"[A-Z]", password)
```

This checks whether the password contains at least one uppercase letter.

### `customtkinter`

`customtkinter` is used to create the graphical user interface.

It gives the app:

- windows
- labels
- buttons
- input boxes
- modern colors
- professional layout

## Installation Steps

### 1. Install Python

Download Python from:

[https://www.python.org/downloads/](https://www.python.org/downloads/)

During installation, tick:

```text
Add Python to PATH
```

### 2. Open the Project Folder

Open the folder named:

```text
Password Strength Checker
```

### 3. Open a Terminal

In VS Code, open the terminal:

```text
Terminal > New Terminal
```

### 4. Install Required Package

Run:

```bash
pip install -r requirements.txt
```

## VS Code Setup Instructions

1. Install VS Code from [https://code.visualstudio.com/](https://code.visualstudio.com/).
2. Open VS Code.
3. Install the Python extension from Microsoft.
4. Click `File > Open Folder`.
5. Select the `Password Strength Checker` folder.
6. Open `password_strength_checker.py`.
7. Select your Python interpreter if VS Code asks.
8. Open a terminal and install the package:

```bash
pip install -r requirements.txt
```

## How To Run The Project

In the project folder, run:

```bash
python password_strength_checker.py
```

If `python` does not work, try:

```bash
py password_strength_checker.py
```

The GUI window should open.

## How The Program Works Step By Step

1. The program imports `re` for pattern checking.
2. The program imports `customtkinter` for the GUI.
3. The app theme is set to light mode.
4. The function `check_password_rules()` checks each password rule.
5. The function `calculate_strength()` counts how many rules passed.
6. The score is calculated out of 100.
7. The GUI window is created with the class `PasswordStrengthApp`.
8. The user types a password into the input box.
9. The user clicks `Check Password`.
10. The app reads the password from the input box.
11. The app checks length, uppercase, lowercase, number, and special symbol.
12. The app displays passed or failed for each rule.
13. The app displays `Weak`, `Medium`, or `Strong`.
14. The app displays the security score out of 100.
15. The `Reset` button clears the password and all results.

## Password Strength Logic

There are 5 checks.

Each check is worth 20 points:

```text
5 checks x 20 points = 100 points
```

Strength labels:

```text
0 to 40   = Weak
60 to 80  = Medium
100       = Strong
```

Examples:

```text
abc       = Weak, 20 / 100
Abcdef12  = Medium, 80 / 100
Abcd@123  = Strong, 100 / 100
```

## Sample Output Screenshots Description

### Before Checking

The window shows:

- title: Password Strength Checker
- password input box
- Check Password button
- Reset button
- Strength: Not checked
- Security Score: 0 / 100
- all detailed checks marked as Pending

### Weak Password Example

If the user enters:

```text
abc
```

The app shows:

- Strength: Weak
- Security Score: 20 / 100
- Failed length check
- Failed uppercase check
- Passed lowercase check
- Failed number check
- Failed special symbol check

### Strong Password Example

If the user enters:

```text
Abcd@123
```

The app shows:

- Strength: Strong
- Security Score: 100 / 100
- all detailed checks passed
- green result text

## Complete Source Code Explanation

The source code in `password_strength_checker.py` is written with beginner comments on almost every line.

Important parts:

### Password Checking Function

```python
def check_password_rules(password):
```

This function receives the password and returns results for all rules.

### Strength Calculation Function

```python
def calculate_strength(rule_results):
```

This function counts passed checks and calculates the score.

### Main App Class

```python
class PasswordStrengthApp(ctk.CTk):
```

This class creates the full GUI window.

### Button Action

```python
command=self.check_password
```

This connects the Check Password button to the checking function.

### Reset Action

```python
command=self.reset_app
```

This connects the Reset button to the reset function.

## Common Errors And Solutions

### Error: `ModuleNotFoundError: No module named 'customtkinter'`

Cause:

`customtkinter` is not installed.

Solution:

```bash
pip install -r requirements.txt
```

### Error: `python is not recognized`

Cause:

Python was not added to PATH.

Solution:

- Reinstall Python.
- Tick `Add Python to PATH`.
- Or try:

```bash
py password_strength_checker.py
```

### Error: App window does not open

Cause:

The program may not be running from the correct folder.

Solution:

Open the terminal inside the `Password Strength Checker` folder and run:

```bash
python password_strength_checker.py
```

### Error: VS Code cannot find Python

Cause:

VS Code has not selected a Python interpreter.

Solution:

1. Press `Ctrl + Shift + P`.
2. Search for `Python: Select Interpreter`.
3. Choose your installed Python version.

## Beginner Practice Ideas

After this project works, try changing:

- the window size
- the button colors
- the strength score rules
- the placeholder text
- the app title

Small changes are the best way to learn.
