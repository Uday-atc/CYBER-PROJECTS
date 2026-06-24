# 🔍 Phishing URL Detector

A cybersecurity educational tool that analyzes URLs to detect phishing and malicious characteristics. Built with Python and Tkinter for a modern, user-friendly interface.

## 📋 Table of Contents
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Security Checks](#security-checks)
- [Risk Scoring System](#risk-scoring-system)
- [Troubleshooting](#troubleshooting)
- [Educational Purpose](#educational-purpose)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

✅ **HTTPS Security Check** - Detects if URL uses secure connection
✅ **IP Address Detection** - Identifies if URL uses IP instead of domain
✅ **URL Length Analysis** - Flags suspiciously long URLs
✅ **Keyword Detection** - Searches for phishing-related keywords
✅ **Subdomain Analysis** - Detects abnormal subdomain structures
✅ **Domain Verification** - Checks if domain exists
✅ **Risk Scoring** - Calculates risk from 0-100
✅ **Modern GUI** - User-friendly Tkinter interface
✅ **Detailed Reports** - Comprehensive analysis with recommendations
✅ **Cross-Platform** - Works on Windows, Linux, macOS

## 🔧 Requirements

### System Requirements
- Python 3.7 or higher
- Windows 10+, Ubuntu 18.04+, macOS 10.14+, or Kali Linux
- 100MB free disk space
- Network connection (for domain verification)

### Python Requirements
- Python 3.7+ (includes tkinter by default)
- No external pip packages required (uses only Python standard library)

### Optional Dependencies (for future enhancements)
```
requests>=2.28.0
dnspython>=2.3.0
whois>=0.9
```

## 📥 Installation

### Step 1: Check Python Installation

**Windows:**
```bash
python --version
```

**Linux/Kali Linux/macOS:**
```bash
python3 --version
```

If Python is not installed, download from [python.org](https://www.python.org/downloads/)

### Step 2: Download Project Files

**Option A: Clone from GitHub**
```bash
git clone https://github.com/yourusername/phishing-url-detector.git
cd phishing-url-detector
```

**Option B: Manual Download**
1. Download the `.zip` file from GitHub
2. Extract to a folder
3. Open that folder in terminal/CMD

### Step 3: Install Dependencies

**Windows:**
```bash
pip install -r requirements.txt
```

**Linux/Kali Linux/macOS:**
```bash
pip3 install -r requirements.txt
```

**Note:** The requirements.txt file is empty because this project uses only Python's built-in libraries.

### Step 4: Verify Installation

```bash
# Windows
python phishing_detector.py

# Linux/macOS
python3 phishing_detector.py
```

If the GUI window opens, installation is successful!

## 🚀 Usage

### Running the Application

**Windows (Command Prompt):**
```bash
python phishing_detector.py
```

**Windows (PowerShell):**
```bash
python phishing_detector.py
```

**Linux/Kali Linux:**
```bash
python3 phishing_detector.py
```

**macOS:**
```bash
python3 phishing_detector.py
```

### How to Use

1. **Open the application** - Double-click `phishing_detector.py` or run from terminal
2. **Enter a URL** - Type or paste a URL in the input field
3. **Click "Analyze URL"** - The tool will analyze the URL
4. **Review Results** - Read the detailed security analysis
5. **Check Risk Level** - See the overall risk score and recommendation
6. **Clear Results** - Click "Clear" to analyze another URL

### Example URLs to Test

**Safe URLs:**
- https://www.google.com
- https://github.com
- https://python.org

**Suspicious URLs (for testing):**
- http://192.168.1.1/admin/login
- https://secure-paypal-verify-account.xyz/
- http://login-verify-secure-bank-account.com/confirm

## 📁 Project Structure

```
phishing-url-detector/
│
├── phishing_detector.py       # Main application file
├── requirements.txt            # Project dependencies (currently empty)
├── README.md                   # This file
├── LICENSE                     # License information
│
└── documentation/
    ├── INSTALLATION.md         # Detailed installation guide
    ├── USAGE_GUIDE.md         # How to use the tool
    ├── TROUBLESHOOTING.md     # Common errors and fixes
    └── ARCHITECTURE.md        # Technical explanation
```

## 🔍 How It Works

### URL Analysis Process

```
User Input URL
    ↓
Parse URL Components (domain, path, protocol)
    ↓
Run Security Checks (6 different checks)
    ↓
Calculate Risk Score (0-100)
    ↓
Generate Report
    ↓
Display Results with Recommendations
```

### Code Structure

**Part 1: URL Analysis Functions**
- `extract_url_parts()` - Break down URL into components
- `check_https()` - Verify HTTPS usage
- `check_ip_address()` - Detect IP-based URLs
- `check_url_length()` - Analyze URL length
- `check_suspicious_keywords()` - Find phishing keywords
- `check_subdomain_count()` - Count subdomains
- `check_domain_age()` - Verify domain existence

**Part 2: Risk Scoring**
- `calculate_risk_score()` - Combine checks into final score

**Part 3: Main Detection**
- `analyze_url()` - Orchestrate all checks

**Part 4: GUI Application**
- `PhishingDetectorGUI` - Tkinter interface class

**Part 5: Entry Point**
- `if __name__ == '__main__'` - Program startup

## 🛡️ Security Checks

### 1. HTTPS Security
- **What it checks:** Is the connection encrypted?
- **Risk if failed:** 5 points
- **Phishing indicator:** HTTP (unencrypted) is less secure

### 2. IP Address Detection
- **What it checks:** Does URL use IP instead of domain?
- **Risk if failed:** 30 points
- **Phishing indicator:** Phishers hide real domain using IP (192.168.1.1)

### 3. URL Length Analysis
- **What it checks:** Is URL longer than 75 characters?
- **Risk if failed:** 15 points
- **Phishing indicator:** Long URLs hide malicious content

### 4. Suspicious Keywords
- **What it checks:** Does URL contain phishing keywords?
- **Risk if failed:** 20 points
- **Keywords detected:** login, verify, secure, bank, paypal, amazon, etc.
- **Phishing indicator:** Common phishing terminology

### 5. Subdomain Analysis
- **What it checks:** Does URL have too many subdomains?
- **Risk if failed:** 10 points
- **Phishing indicator:** More than 3 dots (subdomains) is suspicious

### 6. Domain Verification
- **What it checks:** Does the domain actually exist?
- **Risk if failed:** 25 points
- **Phishing indicator:** Domain doesn't resolve to IP address

## 📊 Risk Scoring System

### Score Breakdown

```
Score Range    | Risk Level | Color  | Recommendation
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
0-20          | LOW        | Green  | Safe to use
21-50         | MEDIUM     | Orange | Be cautious
51-100        | HIGH       | Red    | DO NOT USE
```

### Example Calculations

**Example 1: Google.com**
- HTTPS: ✓ (0 pts)
- IP Check: ✓ (0 pts)
- URL Length: ✓ (0 pts)
- Keywords: ✓ (0 pts)
- Subdomains: ✓ (0 pts)
- Domain exists: ✓ (0 pts)
- **Total: 0/100 - LOW RISK**

**Example 2: Phishing URL**
- HTTPS: ✗ (+5 pts)
- IP Check: ✓ (0 pts)
- URL Length: ✗ (+15 pts)
- Keywords: ✗ (+20 pts)
- Subdomains: ✗ (+10 pts)
- Domain exists: ✓ (0 pts)
- **Total: 50/100 - MEDIUM RISK**

## 🖥️ Platform-Specific Instructions

### Windows 10/11

**Method 1: Command Prompt**
```bash
cd C:\Users\YourName\Downloads\phishing-url-detector
python phishing_detector.py
```

**Method 2: Double-click**
1. Right-click `phishing_detector.py`
2. Select "Open with Python"
3. Application launches

**Method 3: Windows Terminal**
```bash
python phishing_detector.py
```

### Linux / Kali Linux

**Terminal:**
```bash
cd ~/Downloads/phishing-url-detector
python3 phishing_detector.py
```

**Make executable:**
```bash
chmod +x phishing_detector.py
./phishing_detector.py
```

### macOS

**Terminal:**
```bash
cd ~/Downloads/phishing-url-detector
python3 phishing_detector.py
```

## 🛠️ VS Code Setup

### Step 1: Install VS Code
Download from [code.visualstudio.com](https://code.visualstudio.com)

### Step 2: Install Python Extension
- Open VS Code
- Click Extensions icon (Ctrl+Shift+X)
- Search "Python"
- Install by Microsoft

### Step 3: Open Project
- File → Open Folder
- Select `phishing-url-detector` folder

### Step 4: Run Program
- Open `phishing_detector.py`
- Click "Run" button (top right) or press F5
- Or press Ctrl+` to open terminal and type:
  ```bash
  python phishing_detector.py
  ```

### Step 5: Debug (Optional)
- Set breakpoints by clicking left margin
- Press F5 to start debugging
- Step through code line by line

## ❓ Troubleshooting

### Error 1: "ModuleNotFoundError: No module named 'tkinter'"

**Cause:** Tkinter is not installed with Python

**Solution:**
```bash
# Windows
pip install tk

# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter

# Kali Linux
sudo apt-get install python3-tk

# macOS
brew install python-tk@3.9
```

### Error 2: "Python is not recognized"

**Cause:** Python not in system PATH

**Solution Windows:**
1. Uninstall Python
2. Reinstall from python.org
3. **IMPORTANT:** Check "Add Python to PATH"
4. Restart computer

**Solution Linux:**
```bash
# Use python3 instead
python3 phishing_detector.py
```

### Error 3: "Permission denied"

**Cause:** File doesn't have execute permission

**Solution Linux/macOS:**
```bash
chmod +x phishing_detector.py
./phishing_detector.py
```

### Error 4: GUI doesn't appear / Window is black

**Cause:** Display server issue (common on remote Linux)

**Solution:**
- Run on local machine with display
- Use SSH with X11 forwarding:
  ```bash
  ssh -X user@host
  python3 phishing_detector.py
  ```

### Error 5: Socket/Network errors when checking domain

**Cause:** No internet connection or firewall blocking

**Solution:**
- Check internet connection
- Check firewall settings
- Disable VPN temporarily
- Tool still works without domain verification

## 📚 Educational Purpose

This project is designed for **Cybersecurity students** to learn:

✅ URL structure and components
✅ Common phishing techniques
✅ Security analysis methodology
✅ Python programming fundamentals
✅ GUI development with Tkinter
✅ Pattern matching with regular expressions
✅ Network programming basics
✅ Risk scoring algorithms

### Learning Outcomes

After completing this project, you will understand:
- How URLs work and what can be suspicious
- How to analyze URLs programmatically
- How to build a security tool
- How to create professional GUIs
- How to structure large Python projects
- Security best practices

### Enhancement Ideas

**Beginner Level:**
- Add URL history logging
- Export results to CSV
- Add more suspicious keywords
- Create configuration file

**Intermediate Level:**
- Add machine learning classification
- Integrate whois library for domain age
- Add SSL certificate checking
- Database storage with SQLite

**Advanced Level:**
- Browser extension version
- Real-time threat feeds
- API development
- Neural network classifier

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/NewFeature`)
3. Commit changes (`git commit -m 'Add NewFeature'`)
4. Push to branch (`git push origin feature/NewFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

### MIT License Summary
- ✅ Use commercially
- ✅ Modify code
- ✅ Distribute
- ❌ Provide warranty
- ❌ Hold liable

## 🔗 Resources

- [Python Documentation](https://docs.python.org/)
- [Tkinter Tutorial](https://docs.python.org/3/library/tkinter.html)
- [OWASP Phishing](https://owasp.org/www-community/attacks/phishing)
- [URL Security](https://en.wikipedia.org/wiki/URL)
- [Python Security Best Practices](https://python.readthedocs.io/en/latest/library/security_warnings.html)

## 📧 Support

For issues, questions, or suggestions:
1. Check the Troubleshooting section
2. Search existing GitHub issues
3. Create a new GitHub issue with details
4. Contact the developer

## 🌟 Acknowledgments

- Python community
- Tkinter documentation
- Cybersecurity educators
- Open-source contributors

---

**Made with ❤️ for Cybersecurity Education**

Last Updated: June 2026
Version: 1.0.0
