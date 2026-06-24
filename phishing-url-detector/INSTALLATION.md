# 📥 INSTALLATION GUIDE - Phishing URL Detector

Complete step-by-step installation instructions for Windows, Linux, Kali Linux, and macOS.

---

## Table of Contents
1. [Windows Installation](#windows-installation)
2. [Linux Installation](#linux-installation)
3. [Kali Linux Installation](#kali-linux-installation)
4. [macOS Installation](#macos-installation)
5. [VS Code Setup](#vs-code-setup)
6. [Verification](#verification)
7. [Common Issues](#common-issues)

---

## 🪟 Windows Installation

### Prerequisites Check

1. **Open Command Prompt**
   - Press `Windows Key + R`
   - Type: `cmd`
   - Press Enter

2. **Check Python Installation**
   ```bash
   python --version
   ```
   
   Should show something like: `Python 3.9.0` or higher

### If Python is NOT Installed

1. **Download Python**
   - Visit: https://www.python.org/downloads/
   - Click "Download Python 3.11" (or latest version)
   - Download the .exe file

2. **Run Python Installer**
   - Double-click the downloaded `.exe` file
   - **IMPORTANT:** Check the box: "Add Python to PATH"
   - Click "Install Now"
   - Wait for installation to complete

3. **Restart Computer**
   - Restart your computer
   - This ensures PATH changes take effect

4. **Verify Installation**
   ```bash
   python --version
   ```

### Download Project Files

**Method 1: Using Git (If installed)**
```bash
git clone https://github.com/yourusername/phishing-url-detector.git
cd phishing-url-detector
```

**Method 2: Manual Download**
1. Visit GitHub repository
2. Click "Code" → "Download ZIP"
3. Extract ZIP file to desired location
4. Remember the folder path

### Open Project in Command Prompt

```bash
# Navigate to project folder (replace path with your actual path)
cd C:\Users\YourUsername\Downloads\phishing-url-detector

# List files to verify (should show phishing_detector.py)
dir
```

### Run the Application

```bash
python phishing_detector.py
```

**Expected Result:** A window titled "Phishing URL Detector" opens

### Alternative: Run with Double-Click

1. Right-click `phishing_detector.py`
2. Select "Open with" → "Python"
3. Application launches

---

## 🐧 Linux Installation

### Prerequisites Check

Open Terminal (Ctrl + Alt + T):

```bash
# Check Python version
python3 --version

# Check if pip is installed
pip3 --version

# Check if tkinter is installed
python3 -m tkinter
```

A small window should appear. If it does, tkinter is installed.

### If Python or Tkinter is NOT Installed

**Ubuntu/Debian-based:**
```bash
# Update package list
sudo apt-get update

# Install Python and tkinter
sudo apt-get install python3 python3-tk python3-pip

# Verify installation
python3 --version
python3 -m tkinter
```

**Fedora:**
```bash
sudo dnf install python3 python3-tkinter python3-pip
```

**Arch:**
```bash
sudo pacman -S python tk python-pip
```

### Download Project Files

```bash
# Navigate to desired folder
cd ~/Downloads

# Clone from GitHub (if git installed)
git clone https://github.com/yourusername/phishing-url-detector.git

# OR manually download and extract

# Navigate to project folder
cd phishing-url-detector
```

### Install Dependencies

```bash
# Install requirements (currently empty but good practice)
pip3 install -r requirements.txt
```

### Run the Application

```bash
python3 phishing_detector.py
```

**Expected Result:** Phishing URL Detector window opens

### Alternative: Make File Executable

```bash
# Make script executable
chmod +x phishing_detector.py

# Run directly
./phishing_detector.py
```

### Optional: Create Desktop Shortcut

Create a file named `phishing-detector.desktop`:

```ini
[Desktop Entry]
Type=Application
Name=Phishing URL Detector
Exec=python3 /home/username/path/to/phishing_detector.py
Icon=security
Categories=Utility;Security;
```

Save in `~/.local/share/applications/` and the app appears in menu.

---

## 🔴 Kali Linux Installation

Kali Linux is similar to Ubuntu/Debian with some variations.

### Prerequisites Check

```bash
# Check Python
python3 --version

# Check tkinter
python3 -m tkinter

# Check pip
pip3 --version
```

### Install Requirements

```bash
# Update package list
sudo apt-get update

# Install Python and GUI components
sudo apt-get install python3 python3-tk python3-pip git

# Verify
python3 -m tkinter
```

### Download Project

**Option 1: Using Git (Recommended for Kali)**
```bash
# Clone repository
git clone https://github.com/yourusername/phishing-url-detector.git

# Navigate to folder
cd phishing-url-detector
```

**Option 2: Manual Download**
```bash
# Create project folder
mkdir phishing-detector
cd phishing-detector

# Download files manually and place them here
```

### Install Dependencies

```bash
pip3 install -r requirements.txt
```

### Run Application

```bash
python3 phishing_detector.py
```

### Run in Background (Optional)

```bash
# Run in background with nohup
nohup python3 phishing_detector.py &

# Or use screen for persistent session
screen -S phishing
python3 phishing_detector.py
# Press Ctrl+A then D to detach
```

### Add to Kali Menu (Optional)

```bash
# Create launcher
sudo nano /usr/share/applications/phishing-detector.desktop

# Add this content:
[Desktop Entry]
Type=Application
Name=Phishing URL Detector
Exec=python3 /full/path/to/phishing_detector.py
Icon=security
Categories=Security;Utility;
```

Save and it appears in applications menu.

---

## 🍎 macOS Installation

### Prerequisites Check

Open Terminal (Cmd + Space, type "Terminal"):

```bash
# Check Python
python3 --version

# Check pip
pip3 --version

# Check tkinter
python3 -m tkinter
```

### If Python is NOT Installed

**Method 1: Using Homebrew (Recommended)**
```bash
# Install Homebrew if not present
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python and tkinter
brew install python-tk

# Verify
python3 --version
python3 -m tkinter
```

**Method 2: Download Installer**
1. Visit https://www.python.org/downloads/
2. Download macOS installer
3. Run installer
4. Follow installation steps

### Download Project Files

```bash
# Navigate to desired folder
cd ~/Downloads

# Clone repository
git clone https://github.com/yourusername/phishing-url-detector.git

# Navigate to project
cd phishing-url-detector
```

### Install Dependencies

```bash
pip3 install -r requirements.txt
```

### Run Application

```bash
python3 phishing_detector.py
```

### Create Application Bundle (Optional)

Create a script named `run.sh`:

```bash
#!/bin/bash
cd "$(dirname "$0")"
python3 phishing_detector.py
```

Make it executable:
```bash
chmod +x run.sh
./run.sh
```

---

## 🔧 VS Code Setup

### Step 1: Install VS Code

1. Visit: https://code.visualstudio.com/
2. Download for your OS
3. Install and open VS Code

### Step 2: Install Extensions

1. Click **Extensions** icon (Ctrl+Shift+X)
2. Search "Python"
3. Install "Python" by Microsoft
4. Search "Pylance"
5. Install "Pylance" (optional but helpful)

### Step 3: Open Project Folder

1. Click **File** → **Open Folder**
2. Navigate to `phishing-url-detector` folder
3. Click **Select Folder**
4. VS Code opens the project

### Step 4: Select Python Interpreter

1. Press **Ctrl + Shift + P** (or Cmd+Shift+P on Mac)
2. Type "Python: Select Interpreter"
3. Choose Python 3.x version
4. It shows in bottom-left status bar

### Step 5: Run the Program

**Method 1: Run Button**
1. Open `phishing_detector.py`
2. Click "Run" button (top-right)
3. Program executes

**Method 2: Terminal**
1. Press **Ctrl + `** (backtick) to open terminal
2. Type: `python phishing_detector.py` (Windows) or `python3 phishing_detector.py` (Mac/Linux)
3. Press Enter

**Method 3: F5 Debug**
1. Press **F5**
2. Choose "Python" as environment
3. Program runs with debugging enabled

### Step 6: Debugging (Optional)

1. Click left margin to add **breakpoint** (red dot appears)
2. Press **F5** to start debugging
3. Program stops at breakpoint
4. Use debug controls to step through code

### Useful VS Code Shortcuts

```
Ctrl+S          - Save file
Ctrl+/          - Comment/uncomment code
Ctrl+Shift+P    - Command palette
Ctrl+`          - Open/close terminal
F5              - Run/debug
Ctrl+B          - Toggle sidebar
Alt+Up/Down     - Move line
Ctrl+D          - Select word
```

### Create Launch Configuration (Optional)

Create `.vscode/launch.json`:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: Phishing Detector",
            "type": "python",
            "request": "launch",
            "program": "${workspaceFolder}/phishing_detector.py",
            "console": "integratedTerminal",
            "justMyCode": true
        }
    ]
}
```

Now just press F5 to run.

---

## ✅ Verification

### Check Installation

Run this command in terminal/CMD:

```bash
# Windows
python phishing_detector.py

# Linux/macOS
python3 phishing_detector.py
```

### Expected Output

1. ✅ No error messages
2. ✅ Window opens titled "Phishing URL Detector"
3. ✅ GUI shows with all elements
4. ✅ You can type in URL field
5. ✅ Buttons respond to clicks

### Test the Tool

```
1. Type: https://www.google.com
2. Click "Analyze URL"
3. Should show results with LOW risk
```

---

## ⚠️ Common Issues

### Issue 1: "python: command not found" (Linux/Mac)

**Solution:** Use `python3` instead
```bash
python3 phishing_detector.py
```

### Issue 2: "No module named 'tkinter'"

**Solution:**

Windows:
```bash
pip install tk
```

Linux/Kali:
```bash
sudo apt-get install python3-tk
```

macOS:
```bash
brew install python-tk
```

### Issue 3: "Permission denied" (Linux/Mac)

**Solution:**
```bash
chmod +x phishing_detector.py
./phishing_detector.py
```

### Issue 4: Python not in PATH (Windows)

**Solution:**
1. Uninstall Python
2. Reinstall from https://www.python.org/
3. **CHECK** "Add Python to PATH" during installation
4. Restart computer

### Issue 5: Window doesn't open (Linux Remote)

**Solution:** Use X11 forwarding
```bash
ssh -X user@host
python3 phishing_detector.py
```

### Issue 6: "module imported but unused" warning in VS Code

**Solution:** This is fine. Add `# noqa` comment:
```python
import tkinter as tk  # noqa
```

### Issue 7: Tkinter window very small on high-DPI monitors

**Solution:** Add to script (line 50):
```python
self.root.tk.call('tk', 'scaling', 2.0)
```

---

## 🎯 Verification Checklist

- [ ] Python 3.7+ installed
- [ ] Command `python --version` works
- [ ] Project folder accessible
- [ ] Can open `phishing_detector.py` in editor
- [ ] No import errors
- [ ] GUI window opens
- [ ] Can type in URL field
- [ ] "Analyze" button works
- [ ] Results display correctly
- [ ] "Clear" button clears results

If all checkboxes are checked ✅, installation is complete!

---

**Next Steps:**
1. See USAGE_GUIDE.md for how to use the tool
2. See TROUBLESHOOTING.md for more help
3. See ARCHITECTURE.md for code explanation

Good luck! 🚀
