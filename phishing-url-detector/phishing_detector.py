# ==================== PHISHING URL DETECTOR ====================
# A cybersecurity tool to detect potentially malicious URLs
# Educational Project for Cybersecurity Students
# ================================================================

import tkinter as tk  # Import library for creating graphical user interface
from tkinter import ttk, messagebox, scrolledtext  # Import special widgets and popup windows
import re  # Import library for pattern matching (finding text patterns)
import socket  # Import library for network operations
from urllib.parse import urlparse  # Import tool to break down URLs into parts

# ================================================================
# PART 1: URL ANALYSIS FUNCTIONS
# These functions check different aspects of a URL for suspicious traits
# ================================================================

def extract_url_parts(url):
    """
    Extract different parts of a URL for analysis
    
    Input: url (the website address to check)
    Output: Dictionary with scheme, domain, path, etc.
    """
    try:
        # Parse the URL into its components
        parsed = urlparse(url)
        return {
            'scheme': parsed.scheme,      # http, https, ftp, etc.
            'domain': parsed.netloc,      # The main domain name
            'path': parsed.path,          # The part after domain
            'query': parsed.query,        # Parameters after ?
            'full_url': url               # Complete URL
        }
    except Exception as e:
        # If URL is malformed, return error
        return None

def check_https(url_parts):
    """
    Check if URL uses HTTPS (secure connection)
    
    HTTPS = Secure (Green flag)
    HTTP = Not secure (Red flag)
    """
    if url_parts['scheme'] == 'https':
        return True, "✓ Uses HTTPS (Secure)"
    else:
        return False, "✗ Does NOT use HTTPS (Not Secure)"

def check_ip_address(url_parts):
    """
    Check if URL uses IP address instead of domain name
    
    IP addresses like 192.168.1.1 are suspicious in phishing
    Real websites use proper domain names like google.com
    """
    domain = url_parts['domain']
    
    # Pattern to match IP addresses (numbers separated by dots)
    ip_pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
    
    if re.match(ip_pattern, domain):
        return True, "✗ Uses IP Address (Very Suspicious)"
    else:
        return False, "✓ Uses Domain Name (Normal)"

def check_url_length(url_parts):
    """
    Check if URL is too long
    
    Long URLs (especially >75 characters) often hide the real domain
    Phishers use long URLs to confuse users
    """
    url_length = len(url_parts['full_url'])
    
    if url_length > 75:
        return True, f"✗ URL Too Long ({url_length} characters)"
    else:
        return False, f"✓ URL Length Normal ({url_length} characters)"

def check_suspicious_keywords(url_parts):
    """
    Check for common phishing keywords in URL
    
    Phishers often use words like:
    - login, signin, verify, update
    - secure, confirm, account, bank
    These words trick users into thinking they're on real sites
    """
    
    # List of suspicious keywords commonly found in phishing URLs
    suspicious_keywords = [
        'login', 'signin', 'sign-in',
        'verify', 'confirm',
        'update', 'upgrade',
        'secure', 'security',
        'bank', 'banking',
        'account', 'accounts',
        'password', 'passwd',
        'auth', 'authenticate',
        'paypal', 'amazon', 'apple', 'google',  # Popular brands used in phishing
        'admin', 'administrator'
    ]
    
    # Combine all URL parts into one text to search
    url_text = (url_parts['domain'] + url_parts['path'] + url_parts['query']).lower()
    
    # Check for each suspicious keyword
    found_keywords = []
    for keyword in suspicious_keywords:
        if keyword in url_text:
            found_keywords.append(keyword)
    
    if found_keywords:
        return True, f"✗ Found Suspicious Keywords: {', '.join(found_keywords)}"
    else:
        return False, "✓ No Suspicious Keywords Found"

def check_subdomain_count(url_parts):
    """
    Check number of subdomains
    
    Normal: google.com (0 subdomains)
    Normal: mail.google.com (1 subdomain)
    Suspicious: mail-google-com.phishsite.com (many subdomains)
    
    Too many subdomains might indicate URL spoofing
    """
    domain = url_parts['domain']
    
    # Count dots in domain (subdomains = dots - 1)
    subdomain_count = domain.count('.')
    
    # Typical domains have 1-2 dots
    if subdomain_count > 3:
        return True, f"✗ Too Many Subdomains ({subdomain_count})"
    else:
        return False, f"✓ Normal Subdomain Count ({subdomain_count})"

def check_domain_age(domain):
    """
    Check if domain exists (basic check)
    
    In real scenario, you'd check domain registration date
    For now, we do a simple socket check
    """
    try:
        # Try to find IP address of domain
        # If it fails, domain might not exist
        socket.gethostbyname(domain)
        return False, "✓ Domain Appears to Exist"
    except socket.gaierror:
        # Domain not found
        return True, "✗ Domain Does Not Appear to Exist"
    except Exception:
        # Other network errors - mark as suspicious
        return True, "✗ Could Not Verify Domain"

# ================================================================
# PART 2: RISK SCORING FUNCTION
# This function combines all checks to give a final score
# ================================================================

def calculate_risk_score(checks):
    """
    Calculate overall risk score based on all checks
    
    Each failed check adds to the risk score:
    - 5 points: No HTTPS
    - 30 points: IP Address used
    - 15 points: URL too long
    - 20 points: Suspicious keywords found
    - 10 points: Too many subdomains
    - 25 points: Domain doesn't exist
    
    Total score:
    0-20 = LOW risk (Green)
    21-50 = MEDIUM risk (Yellow)
    51-100 = HIGH risk (Red)
    """
    
    score = 0
    
    # Score calculation based on failed checks
    if checks['https'][0]:  # If no HTTPS
        score += 5
    
    if checks['ip_address'][0]:  # If IP address detected
        score += 30
    
    if checks['url_length'][0]:  # If URL too long
        score += 15
    
    if checks['keywords'][0]:  # If suspicious keywords found
        score += 20
    
    if checks['subdomains'][0]:  # If too many subdomains
        score += 10
    
    if checks['domain_age'][0]:  # If domain doesn't exist
        score += 25
    
    # Determine risk level based on score
    if score <= 20:
        risk_level = "LOW"
        risk_color = "green"
    elif score <= 50:
        risk_level = "MEDIUM"
        risk_color = "orange"
    else:
        risk_level = "HIGH"
        risk_color = "red"
    
    return score, risk_level, risk_color

# ================================================================
# PART 3: MAIN DETECTOR FUNCTION
# Combines all checks and returns comprehensive analysis
# ================================================================

def analyze_url(url):
    """
    Main function to analyze a URL
    
    Input: URL to check
    Output: Dictionary with all analysis results
    """
    
    # Add http:// if user didn't include scheme
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    # Extract URL parts
    url_parts = extract_url_parts(url)
    
    if url_parts is None:
        return {
            'error': True,
            'message': 'Invalid URL format'
        }
    
    # Run all checks
    checks = {
        'https': check_https(url_parts),
        'ip_address': check_ip_address(url_parts),
        'url_length': check_url_length(url_parts),
        'keywords': check_suspicious_keywords(url_parts),
        'subdomains': check_subdomain_count(url_parts),
        'domain_age': check_domain_age(url_parts['domain'])
    }
    
    # Calculate risk score
    score, risk_level, risk_color = calculate_risk_score(checks)
    
    return {
        'error': False,
        'url': url_parts['full_url'],
        'domain': url_parts['domain'],
        'scheme': url_parts['scheme'],
        'checks': checks,
        'score': score,
        'risk_level': risk_level,
        'risk_color': risk_color
    }

# ================================================================
# PART 4: GUI APPLICATION CLASS
# Creates the graphical interface for users
# ================================================================

class PhishingDetectorGUI:
    """
    Graphical User Interface for Phishing URL Detector
    Uses Tkinter for cross-platform compatibility
    """
    
    def __init__(self, root):
        """
        Initialize the GUI window
        
        Input: root - the main Tkinter window
        """
        self.root = root
        self.root.title("Phishing URL Detector | Cybersecurity Tool")
        self.root.geometry("900x750")  # Set window size
        self.root.resizable(True, True)  # Allow window to be resized
        
        # Configure window style with modern appearance
        self.setup_styles()
        
        # Create GUI elements
        self.create_widgets()
    
    def setup_styles(self):
        """
        Configure visual styles for modern appearance
        
        Sets colors, fonts, and theme for professional look
        """
        # Configure ttk theme
        style = ttk.Style()
        style.theme_use('clam')  # Use modern clam theme
        
        # Define color scheme
        self.bg_color = '#f0f0f0'  # Light gray background
        self.primary_color = '#2c3e50'  # Dark blue
        self.accent_color = '#3498db'  # Bright blue
        self.success_color = '#27ae60'  # Green
        self.warning_color = '#f39c12'  # Orange
        self.danger_color = '#e74c3c'  # Red
        
        # Configure root window colors
        self.root.config(bg=self.bg_color)
        
        # Configure styles for buttons, labels, etc.
        style.configure('Title.TLabel', font=('Segoe UI', 18, 'bold'), background=self.bg_color)
        style.configure('Normal.TLabel', font=('Segoe UI', 10), background=self.bg_color)
        style.configure('Button.TButton', font=('Segoe UI', 10, 'bold'))
    
    def create_widgets(self):
        """
        Create all GUI elements and arrange them
        """
        
        # ============== HEADER SECTION ==============
        header_frame = tk.Frame(self.root, bg=self.primary_color, height=80)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = tk.Label(
            header_frame,
            text="🔍 PHISHING URL DETECTOR",
            font=('Segoe UI', 20, 'bold'),
            fg='white',
            bg=self.primary_color
        )
        title_label.pack(pady=15)
        
        subtitle_label = tk.Label(
            header_frame,
            text="Analyze URLs for phishing and security threats",
            font=('Segoe UI', 10),
            fg='#ecf0f1',
            bg=self.primary_color
        )
        subtitle_label.pack()
        
        # ============== INPUT SECTION ==============
        input_frame = ttk.LabelFrame(
            self.root,
            text="Enter URL to Analyze",
            padding="15"
        )
        input_frame.pack(fill=tk.X, padx=15, pady=10)
        
        # URL input field
        ttk.Label(input_frame, text="URL:").grid(row=0, column=0, sticky='w', padx=5)
        
        self.url_entry = ttk.Entry(input_frame, width=70, font=('Segoe UI', 10))
        self.url_entry.grid(row=0, column=1, padx=5, sticky='ew')
        
        # Placeholder text in entry
        self.url_entry.insert(0, "Example: https://www.google.com")
        self.url_entry.bind('<FocusIn>', self.on_entry_click)
        self.url_entry.bind('<FocusOut>', self.on_entry_focusout)
        
        input_frame.columnconfigure(1, weight=1)
        
        # ============== BUTTON SECTION ==============
        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill=tk.X, padx=15, pady=10)
        
        # Analyze button
        self.analyze_button = tk.Button(
            button_frame,
            text="🔍 Analyze URL",
            command=self.analyze,
            bg=self.accent_color,
            fg='white',
            font=('Segoe UI', 11, 'bold'),
            padx=20,
            pady=10,
            cursor='hand2',
            relief=tk.FLAT
        )
        self.analyze_button.pack(side=tk.LEFT, padx=5)
        
        # Clear button
        clear_button = tk.Button(
            button_frame,
            text="🗑️ Clear",
            command=self.clear_all,
            bg='#95a5a6',
            fg='white',
            font=('Segoe UI', 11, 'bold'),
            padx=20,
            pady=10,
            cursor='hand2',
            relief=tk.FLAT
        )
        clear_button.pack(side=tk.LEFT, padx=5)
        
        # ============== RESULTS SECTION ==============
        results_frame = ttk.LabelFrame(
            self.root,
            text="Analysis Results",
            padding="15"
        )
        results_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        # Risk score display
        self.risk_label = tk.Label(
            results_frame,
            text="Risk Score: Waiting for URL...",
            font=('Segoe UI', 14, 'bold'),
            bg=self.bg_color,
            fg='gray'
        )
        self.risk_label.pack(pady=10)
        
        # Detailed results text area with scrollbar
        self.results_text = scrolledtext.ScrolledText(
            results_frame,
            height=15,
            width=80,
            font=('Courier New', 10),
            bg='white',
            fg=self.primary_color,
            relief=tk.FLAT,
            padx=10,
            pady=10
        )
        self.results_text.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags for colored output
        self.results_text.tag_config('header', font=('Courier New', 12, 'bold'), foreground=self.primary_color)
        self.results_text.tag_config('success', foreground=self.success_color, font=('Courier New', 10, 'bold'))
        self.results_text.tag_config('warning', foreground=self.warning_color, font=('Courier New', 10, 'bold'))
        self.results_text.tag_config('danger', foreground=self.danger_color, font=('Courier New', 10, 'bold'))
        self.results_text.tag_config('normal', foreground=self.primary_color)
        self.results_text.config(state=tk.DISABLED)  # Make read-only
    
    def on_entry_click(self, event):
        """Clear placeholder text when user clicks input field"""
        if self.url_entry.get() == "Example: https://www.google.com":
            self.url_entry.delete(0, tk.END)
            self.url_entry.config(fg='black')
    
    def on_entry_focusout(self, event):
        """Show placeholder text if field is empty"""
        if self.url_entry.get() == "":
            self.url_entry.insert(0, "Example: https://www.google.com")
            self.url_entry.config(fg='gray')
    
    def analyze(self):
        """
        Get URL from input field and analyze it
        Display results in text area
        """
        # Get URL from input field
        url = self.url_entry.get().strip()
        
        # Check if URL is valid
        if not url or url == "Example: https://www.google.com":
            messagebox.showwarning("Error", "Please enter a URL to analyze")
            return
        
        # Analyze the URL
        result = analyze_url(url)
        
        # Display results
        self.display_results(result)
    
    def display_results(self, result):
        """
        Display analysis results in the text area
        
        Input: result dictionary from analyze_url()
        """
        
        # Enable text area for editing
        self.results_text.config(state=tk.NORMAL)
        
        # Clear previous results
        self.results_text.delete(1.0, tk.END)
        
        # Check for errors
        if result.get('error'):
            self.results_text.insert(tk.END, "❌ Error: " + result['message'], 'danger')
            self.results_text.config(state=tk.DISABLED)
            return
        
        # Display header with URL
        self.results_text.insert(tk.END, "═" * 80 + "\n", 'normal')
        self.results_text.insert(tk.END, "URL ANALYSIS REPORT\n", 'header')
        self.results_text.insert(tk.END, "═" * 80 + "\n\n", 'normal')
        
        # Display URL information
        self.results_text.insert(tk.END, f"Analyzed URL: {result['url']}\n", 'normal')
        self.results_text.insert(tk.END, f"Domain: {result['domain']}\n", 'normal')
        self.results_text.insert(tk.END, f"Protocol: {result['scheme'].upper()}\n", 'normal')
        self.results_text.insert(tk.END, "\n" + "─" * 80 + "\n\n", 'normal')
        
        # Display detailed check results
        self.results_text.insert(tk.END, "DETAILED SECURITY CHECKS\n", 'header')
        self.results_text.insert(tk.END, "─" * 80 + "\n\n", 'normal')
        
        # Check results with color coding
        checks = result['checks']
        
        # HTTPS Check
        is_bad, message = checks['https']
        tag = 'danger' if is_bad else 'success'
        self.results_text.insert(tk.END, f"1. HTTPS Security: {message}\n", tag)
        
        # IP Address Check
        is_bad, message = checks['ip_address']
        tag = 'danger' if is_bad else 'success'
        self.results_text.insert(tk.END, f"2. IP Address Check: {message}\n", tag)
        
        # URL Length Check
        is_bad, message = checks['url_length']
        tag = 'warning' if is_bad else 'success'
        self.results_text.insert(tk.END, f"3. URL Length: {message}\n", tag)
        
        # Suspicious Keywords Check
        is_bad, message = checks['keywords']
        tag = 'danger' if is_bad else 'success'
        self.results_text.insert(tk.END, f"4. Keyword Analysis: {message}\n", tag)
        
        # Subdomains Check
        is_bad, message = checks['subdomains']
        tag = 'warning' if is_bad else 'success'
        self.results_text.insert(tk.END, f"5. Subdomain Count: {message}\n", tag)
        
        # Domain Age Check
        is_bad, message = checks['domain_age']
        tag = 'danger' if is_bad else 'success'
        self.results_text.insert(tk.END, f"6. Domain Verification: {message}\n", tag)
        
        self.results_text.insert(tk.END, "\n" + "─" * 80 + "\n\n", 'normal')
        
        # Display risk assessment
        self.results_text.insert(tk.END, "RISK ASSESSMENT\n", 'header')
        self.results_text.insert(tk.END, "─" * 80 + "\n\n", 'normal')
        
        score = result['score']
        risk_level = result['risk_level']
        
        # Risk level with color coding
        risk_tag = 'success' if risk_level == 'LOW' else 'warning' if risk_level == 'MEDIUM' else 'danger'
        self.results_text.insert(tk.END, f"Risk Level: ", 'normal')
        self.results_text.insert(tk.END, f"{risk_level}\n", risk_tag)
        
        self.results_text.insert(tk.END, f"Risk Score: {score}/100\n\n", 'normal')
        
        # Recommendations based on risk level
        if risk_level == 'LOW':
            self.results_text.insert(tk.END, "✓ Recommendation: This URL appears to be safe.\n", 'success')
            self.results_text.insert(tk.END, "  You can proceed with caution.\n", 'success')
        elif risk_level == 'MEDIUM':
            self.results_text.insert(tk.END, "⚠ Recommendation: This URL has some suspicious characteristics.\n", 'warning')
            self.results_text.insert(tk.END, "  Proceed with caution and verify the website.\n", 'warning')
        else:
            self.results_text.insert(tk.END, "✗ Recommendation: This URL appears to be PHISHING!\n", 'danger')
            self.results_text.insert(tk.END, "  DO NOT enter your credentials or download files.\n", 'danger')
            self.results_text.insert(tk.END, "  Report this URL as phishing.\n", 'danger')
        
        self.results_text.insert(tk.END, "\n" + "═" * 80 + "\n", 'normal')
        
        # Update risk label at the top
        risk_color_map = {
            'LOW': self.success_color,
            'MEDIUM': self.warning_color,
            'HIGH': self.danger_color
        }
        self.risk_label.config(
            text=f"Risk Score: {score}/100 - {risk_level}",
            fg=risk_color_map[risk_level]
        )
        
        # Disable text area again
        self.results_text.config(state=tk.DISABLED)
    
    def clear_all(self):
        """Clear all input and results"""
        self.url_entry.delete(0, tk.END)
        self.url_entry.insert(0, "Example: https://www.google.com")
        self.url_entry.config(fg='gray')
        
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete(1.0, tk.END)
        self.results_text.config(state=tk.DISABLED)
        
        self.risk_label.config(text="Risk Score: Waiting for URL...", fg='gray')

# ================================================================
# PART 5: MAIN APPLICATION ENTRY POINT
# This runs when you execute the script
# ================================================================

if __name__ == '__main__':
    """
    Main function - creates window and starts application
    
    This code runs only when you directly execute this file
    (not when you import it as a module)
    """
    
    # Create main window
    root = tk.Tk()
    
    # Create GUI application
    app = PhishingDetectorGUI(root)
    
    # Start the application event loop
    # This keeps the window open and responsive
    root.mainloop()
