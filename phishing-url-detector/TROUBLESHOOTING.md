# 🔧 TROUBLESHOOTING GUIDE - Phishing URL Detector

Common errors and how to fix them. **No problem is unfixable!**

---

## Error Categories

1. [Installation Errors](#installation-errors)
2. [Runtime Errors](#runtime-errors)
3. [GUI/Display Errors](#guidisplay-errors)
4. [Functionality Errors](#functionality-errors)
5. [Platform-Specific Issues](#platform-specific-issues)

---

## 🔴 Installation Errors

### Error 1: "python: command not found"

**Platform:** Linux, macOS

**Full Error Message:**
```
command not found: python
```

**Cause:** Python not installed or not in PATH

**Solution:**

**For Linux/Kali Linux:**
```bash
# Install Python
sudo apt-get update
sudo apt-get install python3 python3-tk

# Use python3 instead
python3 phishing_detector.py
```

**For macOS:**
```bash
# Option 1: Homebrew
brew install python3

# Option 2: Download from python.org
# Then use:
python3 phishing_detector.py
```

**Verification:**
```bash
python3 --version
# Should show: Python 3.x.x
```

---

### Error 2: "python is not recognized as an internal command"

**Platform:** Windows

**Full Error Message:**
```
'python' is not recognized as an internal or external command,
operable program or batch file.
```

**Cause:** Python not in system PATH

**Solution (IMPORTANT):**

1. **Uninstall Python**
   - Press Windows Key + I (Settings)
   - Apps → Apps & Features
   - Find "Python 3.x"
   - Click → Uninstall

2. **Reinstall Python**
   - Visit: https://www.python.org/downloads/
   - Download Windows installer
   - Run installer
   - **CRITICAL:** Check the box: "Add Python to PATH"
   - Click "Install Now"

3. **Restart Computer**
   - This is essential for PATH changes

4. **Verify**
   ```cmd
   python --version
   ```

---

### Error 3: "No module named 'tkinter'"

**Platform:** All platforms

**Full Error Message:**
```
ModuleNotFoundError: No module named 'tkinter'
```

**Cause:** Tkinter not installed with Python

**Solution:**

**Windows:**
```cmd
pip install tk
```

**Linux/Kali:**
```bash
sudo apt-get update
sudo apt-get install python3-tk
```

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-tk
```

**Fedora:**
```bash
sudo dnf install python3-tkinter
```

**macOS:**
```bash
# Option 1: Homebrew
brew install python-tk@3.11

# Option 2: Reinstall Python from python.org
# and select tkinter during installation
```

**Verify:**
```bash
python3 -m tkinter
# A small window should appear
```

---

### Error 4: "Permission denied"

**Platform:** Linux, macOS, Kali

**Full Error Message:**
```
Permission denied
```

**Cause:** Script file doesn't have execute permission

**Solution:**

```bash
# Make file executable
chmod +x phishing_detector.py

# Run it
./phishing_detector.py

# OR use python directly
python3 phishing_detector.py
```

---

### Error 5: "Module not found" for standard library

**Error:**
```
ModuleNotFoundError: No module named 'urllib'
ModuleNotFoundError: No module named 'socket'
ModuleNotFoundError: No module named 're'
```

**Cause:** Incomplete Python installation

**Solution:**

**Windows:**
```cmd
# Reinstall Python, ensuring all options selected
python -m pip install --upgrade pip
```

**Linux:**
```bash
sudo apt-get install python3-distutils
sudo apt-get install python3-dev
```

**Verify:**
```bash
python3 -c "import urllib, socket, re; print('OK')"
```

---

## 🔴 Runtime Errors

### Error 6: "Invalid URL format"

**Appears in:** Application results window

**Error Message:**
```
Error: Invalid URL format
```

**Causes:**
- URL is severely malformed
- Special characters not encoded
- Empty input

**Examples of Invalid URLs:**
```
not a url
ht!tp://weird.com
htp://typo.com
```

**Valid URLs:**
```
https://google.com
google.com (will be converted to https://google.com)
http://example.com
https://subdomain.example.com/path
```

**Solution:**
- Use proper URL format
- Include http:// or https://
- No spaces in URL
- No special characters

---

### Error 7: Socket errors during domain check

**Error Message:**
```
Socket error: [Errno ...] Name or service not known
```

**Cause:** Cannot verify domain (network issue)

**Reasons:**
- No internet connection
- Firewall blocking
- DNS server down
- Domain actually doesn't exist

**Solution:**

1. **Check Internet Connection**
   ```bash
   # Windows/Mac/Linux
   ping google.com
   # Should show response
   ```

2. **Check Firewall**
   - Windows: Settings → Privacy & Security → Windows Defender Firewall
   - Allow Python through firewall

3. **Change DNS Server**
   - Use Google DNS: 8.8.8.8, 8.8.4.4
   - Or Cloudflare DNS: 1.1.1.1, 1.0.0.1

4. **Disable VPN**
   - Some VPNs block DNS lookups

5. **Note:** Tool still works! Domain check is optional. Other checks still run.

---

### Error 8: "TypeError: argument should be a bytes-like object"

**Error Message:**
```
TypeError: argument should be a bytes-like object or ASCII string,
not 'NoneType'
```

**Cause:** URL parsing failed

**Solution:**

Ensure URL is valid:
```
✓ https://google.com
✓ google.com (auto-converted)
✗ None (empty)
✗ (empty string)
```

Check before running analysis:
```python
if url and url.strip():  # URL exists and not empty
    analyze_url(url)
```

---

## 🔴 GUI/Display Errors

### Error 9: Window doesn't appear / "Display cannot open"

**Platform:** Remote Linux/SSH

**Error Message:**
```
_tkinter.TclError: no display name and no $DISPLAY environment variable
```

**Cause:** Running GUI over SSH without X11 forwarding

**Solution:**

**Enable X11 Forwarding:**
```bash
# Connect to server with X11
ssh -X username@server

# Or with compression for slow connection
ssh -XC username@server

# Now run the application
python3 phishing_detector.py
```

**Alternative: Use Xvfb (Virtual Display)**
```bash
sudo apt-get install xvfb
xvfb-run python3 phishing_detector.py
```

**Alternative: Use Server Version**
Create a web interface instead of GUI.

---

### Error 10: GUI window is very small / Text is tiny

**Platform:** High-DPI monitors (4K, 1440p)

**Cause:** Tkinter scaling issue

**Solution:**

Add to code after line 50 in `phishing_detector.py`:
```python
# Add these lines after self.root.resizable(True, True)
self.root.tk.call('tk', 'scaling', 2.0)
```

Or modify window creation:
```python
self.root = tk.Tk()
self.root.tk.call('tk', 'scaling', 2.0)  # Add this
self.root.title("Phishing URL Detector")
```

---

### Error 11: GUI buttons not responding / Freezing

**Cause:** Long-running operations blocking GUI thread

**Symptoms:**
- Button click with no response
- Window becomes "Not Responding"
- GUI is unresponsive for several seconds

**Solution:**

The current design is single-threaded (OK for beginner project).

For improvement, use threading:
```python
import threading

def analyze_threaded(self):
    thread = threading.Thread(target=self.analyze)
    thread.daemon = True
    thread.start()

self.analyze_button = tk.Button(
    button_frame,
    text="Analyze URL",
    command=self.analyze_threaded  # Use threaded version
)
```

---

### Error 12: Results text is unreadable / Colors wrong

**Cause:** Display/theme incompatibility

**Solution:**

Edit colors in `setup_styles()`:
```python
# Modify these values
self.bg_color = '#ffffff'      # Change to white
self.primary_color = '#000000'  # Change to black
self.success_color = '#00aa00'  # Brighter green
self.danger_color = '#ff0000'   # Brighter red
```

Or use system theme:
```python
style = ttk.Style()
style.theme_use('alt')  # Try different themes
# Options: 'alt', 'default', 'classic', 'clam'
```

---

## 🔴 Functionality Errors

### Error 13: All URLs showing as HIGH risk

**Cause:** Domain checking failing

**Issue:**
- Every URL gets 25 points for "domain doesn't exist"
- Even google.com shows HIGH risk

**Solution:**

This is often a network issue. Check:

```bash
# Test domain lookup
nslookup google.com          # Windows
dig google.com               # Linux

# Test internet
ping google.com

# Test Python socket
python3 -c "import socket; print(socket.gethostbyname('google.com'))"
```

If domain lookup fails:
- Check internet connection
- Change DNS server
- Check firewall settings

**Temporary Workaround:**

Comment out domain check in `analyze_url()`:
```python
# Temporarily skip domain check
checks = {
    'https': check_https(url_parts),
    'ip_address': check_ip_address(url_parts),
    'url_length': check_url_length(url_parts),
    'keywords': check_suspicious_keywords(url_parts),
    'subdomains': check_subdomain_count(url_parts),
    # 'domain_age': check_domain_age(url_parts['domain'])  # Comment out
}
```

---

### Error 14: Keyword detection not working

**Symptom:** Obvious keywords not detected (e.g., "login")

**Cause:** Case sensitivity or special formatting

**Example:**
```
URL: https://google-LOGIN.com
Detection: FAILS (checks for lowercase)
```

**Solution:**

The code already converts to lowercase:
```python
url_text = (...).lower()  # Already lowercase
```

Make sure keywords list includes variations:
```python
suspicious_keywords = [
    'login', 'signin', 'sign-in', 'sign_in',  # All variations
    'verify', 'verify-account', 'verify_account',
    # ... more variations ...
]
```

---

### Error 15: Some domains marked as not existing

**Symptom:** Real websites show as "domain doesn't exist"

**Cause:** 
- Network timeout
- Firewall blocking
- ISP filtering
- DNS issues

**Solution:**

This is likely a network configuration issue, not a bug.

Try:
```bash
# Test if domain actually exists
nslookup example.com

# Try different DNS
nslookup example.com 8.8.8.8  # Google DNS

# Trace DNS
tracert example.com  # Windows
traceroute example.com  # Linux/Mac
```

---

## 🔴 Platform-Specific Issues

### Windows Specific

#### Issue: "Python was not found"

**Solution:**
```
1. Open Settings
2. Search "Environment Variables"
3. Click "Edit the system environment variables"
4. Click "Environment Variables"
5. Under "User variables", click "New"
6. Variable name: PYTHONPATH
7. Variable value: C:\Python311\
   (or your Python installation path)
8. Click OK multiple times
9. Restart CMD
```

#### Issue: PowerShell won't run script

**Solution:**
```powershell
# Change execution policy
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then run
python phishing_detector.py
```

#### Issue: Tkinter window very large on high-DPI

**Solution:**
Add to code:
```python
self.root.tk.call('tk', 'scaling', 1.0)  # Adjust as needed
```

---

### Linux/Kali Specific

#### Issue: "libpython3.x.so.1.0: cannot open shared object file"

**Cause:** Python library not found

**Solution:**
```bash
sudo apt-get install python3-dev
sudo ldconfig
```

#### Issue: Cannot start X server for GUI

**Solution:**
```bash
# Check if X is running
echo $DISPLAY

# Install X if missing
sudo apt-get install xserver-xorg

# Start X
startx
```

---

### macOS Specific

#### Issue: "xcrun: error: unable to find utility"

**Cause:** Xcode command line tools missing

**Solution:**
```bash
xcode-select --install
```

#### Issue: "Segmentation fault" when running GUI

**Solution:**
```bash
# Update Python
brew upgrade python3

# Or reinstall
brew uninstall python3
brew install python3
```

---

## 🔍 How to Debug

### Step 1: Read Error Message

Full error message contains:
```
[ERROR TYPE]: [ERROR MESSAGE]
[FILE]: [LINE NUMBER]
[CODE LINE THAT FAILED]
```

Example:
```
ValueError: invalid literal for int() with base 10: 'abc'
File "phishing_detector.py", line 45, in check_https
    ip_value = int(domain_part)
```

### Step 2: Add Debug Prints

```python
def analyze_url(url):
    print(f"DEBUG: Input URL = {url}")  # See what entered
    
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    print(f"DEBUG: Cleaned URL = {url}")
    
    url_parts = extract_url_parts(url)
    print(f"DEBUG: URL Parts = {url_parts}")  # See parsed parts
    # ... rest of function
```

### Step 3: Run with Detailed Output

```bash
# Run with full traceback
python3 -u phishing_detector.py 2>&1 | tee debug.log

# This creates debug.log file with all output
```

### Step 4: Check Specific Parts

```python
# Test URL parsing
from urllib.parse import urlparse
test_url = "https://google.com"
print(urlparse(test_url))

# Test pattern matching
import re
pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
print(re.match(pattern, "192.168.1.1"))

# Test domain lookup
import socket
try:
    print(socket.gethostbyname("google.com"))
except Exception as e:
    print(f"Error: {e}")
```

---

## ✅ Verification Checklist

If your setup is working, all these should pass:

- [ ] `python --version` shows Python 3.7+
- [ ] `python -m tkinter` opens a window
- [ ] `python phishing_detector.py` launches application
- [ ] Can type URL in text field
- [ ] Click "Analyze" button works
- [ ] Results appear immediately
- [ ] Results show risk score
- [ ] Colors display correctly
- [ ] Clear button clears results
- [ ] No error messages appear

---

## 🆘 If Still Having Issues

### Provide Detailed Information:

1. **Your System**
   ```bash
   uname -a          # Linux/Mac
   ver               # Windows (in CMD)
   ```

2. **Python Version**
   ```bash
   python --version
   ```

3. **Full Error Message**
   - Copy entire error message
   - Include file name and line number

4. **Steps to Reproduce**
   - Exactly what you did
   - What happened
   - What you expected

5. **Attempted Solutions**
   - What you already tried

### Contact Support

1. **GitHub Issues**
   - Create detailed issue on GitHub
   - Include all information above

2. **Search Stack Overflow**
   - https://stackoverflow.com/
   - Search error message
   - Many solutions already exist

3. **Python Documentation**
   - https://docs.python.org/
   - Official Python help

4. **Tkinter Resources**
   - https://tkdocs.com/
   - Tkinter tutorial

---

## 🎓 Learning from Errors

Each error is a **learning opportunity**!

**Don't:**
- ❌ Be discouraged by errors
- ❌ Give up immediately
- ❌ Copy-paste random solutions

**Do:**
- ✅ Read error message carefully
- ✅ Understand what went wrong
- ✅ Try to fix it yourself first
- ✅ Learn from the fix

---

**Remember:** Most problems are fixable with patience! 💪

Good luck troubleshooting! 🔍
