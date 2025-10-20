# 🔐 Password Strength Checker

A comprehensive password strength evaluation tool built with Flask, featuring both a modern web interface and a powerful command-line interface (CLI). Analyze password security with real-time feedback, detailed criteria checking, and actionable suggestions.

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![Flask](https://img.shields.io/badge/flask-3.0%2B-green)
![License](https://img.shields.io/badge/license-MIT-blue)

---

## 📋 Table of Contents

- [Features](#-features)
- [Demo Screenshots](#-demo-screenshots)
- [Installation](#-installation)
- [Usage](#-usage)
  - [Web Interface](#web-interface)
  - [Command Line Interface](#command-line-interface)
- [Project Structure](#-project-structure)
- [Password Evaluation Criteria](#-password-evaluation-criteria)
- [API Documentation](#-api-documentation)
- [Configuration](#-configuration)
- [Security Considerations](#-security-considerations)
- [Contributing](#-contributing)
- [License](#-license)
- [Support](#-support)

---

## ✨ Features

### 🌐 Web Interface
- **Real-time Password Analysis** - Instant feedback as you type
- **Visual Strength Indicator** - Color-coded progress bar (Red → Yellow → Blue → Green)
- **Interactive Criteria Checklist** - See which requirements are met
- **Password Visibility Toggle** - Show/hide password option
- **Responsive Design** - Works on desktop, tablet, and mobile devices
- **Modern UI** - Beautiful gradient design with Bootstrap 5
- **Secure** - Client-side processing, passwords never stored

### 💻 Command Line Interface
- **Interactive Mode** - Check multiple passwords in a session
- **Single Password Check** - Quick one-time password evaluation
- **Batch Processing** - Check passwords from a file
- **Colored Output** - Easy-to-read terminal display
- **Progress Bars** - Visual strength indicators in terminal
- **Hidden Input** - Secure password entry (not visible in terminal)
- **Flexible Options** - Multiple command-line arguments

### 🔍 Analysis Features
- ✅ Length requirements (8+ characters, bonus for 12+ and 16+)
- ✅ Character variety checking (uppercase, lowercase, numbers, special)
- ✅ Common password detection (blocks weak passwords)
- ✅ Dictionary word detection
- ✅ Pattern recognition (sequential/repeated characters)
- ✅ Character diversity scoring
- ✅ Detailed feedback and suggestions
- ✅ 100-point scoring system

---

## 🖼️ Demo Screenshots

### Web Interface
```
┌─────────────────────────────────────────────┐
│    🛡️  Password Strength Checker           │
│                                             │
│  [Password Input Field]          [👁️]      │
│  [Check Password Strength Button]          │
│                                             │
│  Strength: Very Strong (92/100)            │
│  ████████████████████████░░░░░              │
│                                             │
│  ✓ Requirements Met:                       │
│    ✅ At least 8 characters                │
│    ✅ Contains uppercase letters           │
│    ✅ Contains lowercase letters           │
│    ✅ Contains numbers                     │
│    ✅ Contains special characters          │
│                                             │
│  💡 Suggestions:                           │
│    • Excellent! Your password is strong    │
└─────────────────────────────────────────────┘
```

### CLI Interface
```bash
╔══════════════════════════════════════════════════════════╗
║         PASSWORD STRENGTH CHECKER CLI v1.0              ║
║              Secure Your Digital Life                    ║
╚══════════════════════════════════════════════════════════╝

Enter password to check (hidden): ********
Show password in results? (y/n): n

============================================================
Password: ********
Strength: Very Strong

████████████████████████████████████████████████░░ 92/100

Password Requirements:
  ✓ At least 8 characters
  ✓ Contains uppercase letters (A-Z)
  ✓ Contains lowercase letters (a-z)
  ✓ Contains numbers (0-9)
  ✓ Contains special characters (!@#$%...)

Feedback & Suggestions:
  ✓ Excellent! Your password is very strong.
============================================================
```

---

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)
- Virtual environment (recommended)

### Step 1: Clone or Download the Repository

```bash
# If using git
git clone https://github.com/Remene8/password-checker.git
cd password-checker

# Or create directory manually
mkdir password_checker
cd password_checker
```

### Step 2: Create Project Structure

```bash
# Create all required directories
mkdir -p utils templates static data

# Create empty __init__.py file
touch utils/__init__.py
```

### Step 3: Set Up Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
# Install Flask
pip install Flask

# Optional: Create requirements.txt
echo "Flask>=3.0.0" > requirements.txt

# Install from requirements.txt
pip install -r requirements.txt
```

### Step 5: Create All Project Files

Copy the code from the provided files into their respective locations:

1. **`app.py`** - Main Flask application (root directory)
2. **`cli.py`** - Command-line interface (root directory)
3. **`utils/password_utils.py`** - Password evaluation logic
4. **`templates/index.html`** - HTML template
5. **`static/style.css`** - CSS styling
6. **`static/script.js`** - JavaScript for real-time checking
7. **`data/common_passwords.txt`** - Common passwords list

### Step 6: Create Common Passwords File

Create `data/common_passwords.txt` with common passwords:

```bash
cat > data/common_passwords.txt << EOF
password
123456
12345678
qwerty
abc123
monkey
letmein
welcome
password1
admin
EOF
```

### Step 7: Verify Installation

```bash
# Check if Flask is installed
python -c "import flask; print(flask.__version__)"

# Verify project structure
ls -la
```

---

## 📖 Usage

### Web Interface

#### Starting the Web Server

```bash
# Make sure you're in the project directory
cd password_checker

# Activate virtual environment (if using)
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Run the Flask application
python app.py
```

#### Access the Application

1. Open your web browser
2. Navigate to: `http://localhost:5000`
3. Enter a password in the input field
4. See real-time feedback as you type
5. Click "Check Password Strength" for full analysis

#### Using the API Endpoint

```bash
# Check password via API
curl -X POST http://localhost:5000/api/check \
  -H "Content-Type: application/json" \
  -d '{"password": "MyP@ssw0rd123"}'
```

**API Response:**
```json
{
  "score": 85,
  "strength": "Very Strong",
  "color": "success",
  "feedback": [
    "✓ Excellent! Your password is very strong."
  ],
  "criteria": {
    "length": true,
    "uppercase": true,
    "lowercase": true,
    "numbers": true,
    "special": true
  }
}
```

---

### Command Line Interface

#### Basic CLI Commands

**1. Interactive Mode (Default)**
```bash
python cli.py
# or
python cli.py -i
# or
python cli.py --interactive
```

**2. Check Single Password**
```bash
# Hidden password (secure)
python cli.py -p "MyP@ssw0rd123"

# Show password in output
python cli.py -p "MyP@ssw0rd123" -s
python cli.py -p "MyP@ssw0rd123" --show
```

**3. Batch Mode (Check Multiple Passwords)**
```bash
# Create a file with passwords
cat > passwords.txt << EOF
Password123
Test@123
SecureP@ssw0rd!
EOF

# Check all passwords from file
python cli.py -f passwords.txt
python cli.py --file passwords.txt
```

**4. Help Menu**
```bash
python cli.py -h
python cli.py --help
```

#### CLI Usage Examples

**Example 1: Interactive Session**
```bash
$ python cli.py

╔══════════════════════════════════════════════════════════╗
║         PASSWORD STRENGTH CHECKER CLI v1.0              ║
║              Secure Your Digital Life                    ║
╚══════════════════════════════════════════════════════════╝

Interactive Mode - Check multiple passwords
Type 'quit' or 'exit' to stop

Enter password to check (hidden): ********
Show password in results? (y/n): n

============================================================
Password: ********
Strength: Strong
...
============================================================

Enter password to check (hidden): quit
Thank you for using Password Strength Checker!
```

**Example 2: Quick Single Check**
```bash
$ python cli.py -p "Test123!"

╔══════════════════════════════════════════════════════════╗
║         PASSWORD STRENGTH CHECKER CLI v1.0              ║
║              Secure Your Digital Life                    ║
╚══════════════════════════════════════════════════════════╝

============================================================
Password: *******
Strength: Medium

████████████████████████████░░░░░░░░░░░░░░░░░░░░░░ 55/100

Password Requirements:
  ✓ At least 8 characters
  ✗ Contains uppercase letters (A-Z)
  ✓ Contains lowercase letters (a-z)
  ✓ Contains numbers (0-9)
  ✓ Contains special characters (!@#$%...)
...
```

**Example 3: Batch Processing**
```bash
$ python cli.py -f passwords.txt

╔══════════════════════════════════════════════════════════╗
║         PASSWORD STRENGTH CHECKER CLI v1.0              ║
║              Secure Your Digital Life                    ║
╚══════════════════════════════════════════════════════════╝

Batch Mode - Checking passwords from file
Found 3 passwords to check

[1/3]
============================================================
...

[2/3]
============================================================
...

[3/3]
============================================================
...
```

---

## 📁 Project Structure

```
password_checker/
│
├── 📄 app.py                      # Flask web application
├── 📄 cli.py                      # Command-line interface
├── 📄 README.md                   # This file
├── 📄 requirements.txt            # Python dependencies
├── 📄 .gitignore                 # Git ignore file
│
├── 📁 utils/                      # Utility modules
│   ├── __init__.py               # Makes utils a package
│   └── password_utils.py         # Password evaluation logic
│
├── 📁 templates/                  # HTML templates
│   └── index.html                # Main web interface
│
├── 📁 static/                     # Static files (CSS, JS)
│   ├── style.css                 # Custom styling
│   └── script.js                 # Real-time checking logic
│
├── 📁 data/                       # Data files
│   └── common_passwords.txt      # Common passwords list
│
└── 📁 venv/                       # Virtual environment (not in git)
    └── ...
```

---

## 🎯 Password Evaluation Criteria

### Scoring System

| Criteria | Points | Bonus Points |
|----------|--------|--------------|
| **Length ≥ 8 chars** | 20 | +10 for ≥12, +10 for ≥16 |
| **Uppercase letters** | 15 | - |
| **Lowercase letters** | 15 | - |
| **Numbers** | 15 | - |
| **Special characters** | 15 | - |
| **Character diversity** | - | +10 if >70% unique |
| **Common password** | -40 | Penalty |
| **Dictionary words** | -10 | Penalty |
| **Repeated chars** | -10 | Penalty |
| **Sequential patterns** | -10 | Penalty |

### Strength Levels

| Score | Strength | Color | Description |
|-------|----------|-------|-------------|
| 0-19 | Very Weak | 🔴 Red | Unacceptable, highly vulnerable |
| 20-39 | Weak | 🟡 Yellow | Needs improvement |
| 40-59 | Medium | 🟣 Purple | Acceptable but not ideal |
| 60-79 | Strong | 🔵 Blue | Good password |
| 80-100 | Very Strong | 🟢 Green | Excellent password |

### Common Patterns Detected

- **Sequential characters**: abc, 123, xyz
- **Repeated characters**: aaa, 111, @@@
- **Common passwords**: password, 123456, qwerty
- **Dictionary words**: love, admin, test
- **Keyboard patterns**: qwerty, asdf, zxcv

---

## 🔌 API Documentation

### Endpoints

#### `GET /`
**Description:** Render the main web interface

**Response:** HTML page

---

#### `POST /check`
**Description:** Check password strength via form submission

**Request:**
- Content-Type: `application/x-www-form-urlencoded`
- Body: `password=MyPassword123`

**Response:** HTML page with results

---

#### `POST /api/check`
**Description:** Check password strength via JSON API

**Request:**
```json
{
  "password": "MyP@ssw0rd123"
}
```

**Response:**
```json
{
  "score": 85,
  "strength": "Very Strong",
  "color": "success",
  "feedback": [
    "✓ Excellent! Your password is very strong."
  ],
  "criteria": {
    "length": true,
    "uppercase": true,
    "lowercase": true,
    "numbers": true,
    "special": true
  }
}
```

**Status Codes:**
- `200 OK` - Success
- `400 Bad Request` - No password provided

---

## ⚙️ Configuration

### Flask Configuration

Edit `app.py` to customize settings:

```python
app.config['SECRET_KEY'] = 'your-secret-key-here'  # Change in production
app.config['DEBUG'] = True                          # Set to False in production
```

### Server Settings

```python
# Change port (default: 5000)
app.run(debug=True, host='0.0.0.0', port=8080)

# Production deployment
app.run(debug=False, host='0.0.0.0', port=80)
```

### Customizing Password Rules

Edit `utils/password_utils.py`:

```python
# Change minimum length
if pwd_length >= 8:  # Change to 10, 12, etc.
    score += 20

# Add more common passwords
self.common_passwords = {
    'password', '123456', 'yourcompany123'
}

# Adjust scoring weights
score += 15  # Change point values
```

### Adding More Common Passwords

Edit `data/common_passwords.txt`:

```bash
# Add one password per line
password
123456
yourcompany
custompassword
```

---

## 🔒 Security Considerations

### Best Practices Implemented

✅ **No Password Storage** - Passwords are never stored or logged
✅ **Client-Side Processing** - Web interface processes passwords in browser
✅ **HTTPS Recommended** - Use SSL/TLS in production
✅ **Hidden Input** - CLI uses `getpass` for secure input
✅ **No Command History** - CLI passwords not saved in terminal history
✅ **Rate Limiting** - Consider implementing for production API
✅ **Input Validation** - All inputs are validated

### Production Deployment Recommendations

1. **Use HTTPS/SSL**
   ```python
   # Use a production WSGI server
   # Install: pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:443 --certfile=cert.pem --keyfile=key.pem app:app
   ```

2. **Disable Debug Mode**
   ```python
   app.config['DEBUG'] = False
   ```

3. **Change Secret Key**
   ```python
   import os
   app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or os.urandom(24)
   ```

4. **Implement Rate Limiting**
   ```bash
   pip install flask-limiter
   ```

5. **Use Environment Variables**
   ```bash
   export FLASK_ENV=production
   export SECRET_KEY=your-secret-key
   ```

6. **Add CORS Headers** (if needed)
   ```bash
   pip install flask-cors
   ```

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Reporting Bugs

1. Check if the bug has already been reported
2. Create a new issue with:
   - Clear title and description
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots if applicable

### Suggesting Features

1. Create an issue with the `enhancement` label
2. Describe the feature and its benefits
3. Provide examples if possible

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Test thoroughly
5. Commit: `git commit -m "Add feature"`
6. Push: `git push origin feature-name`
7. Create a Pull Request

### Code Style

- Follow PEP 8 for Python code
- Use meaningful variable names
- Add comments for complex logic
- Update documentation as needed

---

## 📝 License

This project is licensed under the MIT License.

```
MIT License

Copyright (c) 2025 Daiminah Nehemiah

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 💬 Support

### Documentation

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Python Documentation](https://docs.python.org/3/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)

### Getting Help

- 📧 Email: daiminahnehemiah3@gmail.com
- 🐛 Issues: [GitHub Issues](https://github.com/Remene8/password-checker/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/Remene8/password-checker/discussions)

### FAQ

**Q: Does this tool store my passwords?**  
A: No, passwords are never stored, logged, or transmitted anywhere except for evaluation.

**Q: Can I use this in production?**  
A: Yes, but follow the security recommendations and use HTTPS.

**Q: How accurate is the password strength evaluation?**  
A: The tool provides a good estimation based on common security criteria, but no tool is 100% accurate.

**Q: Can I customize the scoring algorithm?**  
A: Yes, edit `utils/password_utils.py` to adjust criteria and point values.

**Q: Does this work offline?**  
A: Yes, both web and CLI interfaces work completely offline.

---

## 🎉 Acknowledgments

- Bootstrap team for the UI framework
- Flask community for the web framework
- Security researchers for password strength guidelines
- All contributors and users

---

## 📊 Changelog

### Version 1.0.0 (2025-10-19)
- ✨ Initial release
- 🌐 Web interface with real-time checking
- 💻 Command-line interface with multiple modes
- 🔍 Comprehensive password analysis
- 📝 Detailed feedback and suggestions
- 🎨 Modern, responsive design

---

## 🚀 Roadmap

- [ ] Add password generation feature
- [ ] Implement password strength history tracking
- [ ] Add multi-language support (i18n)
- [ ] Create Docker container
- [ ] Add password breach database checking
- [ ] Implement dark mode toggle
- [ ] Add export functionality (PDF reports)
- [ ] Create REST API documentation with Swagger
- [ ] Add unit tests and CI/CD
- [ ] Mobile app (React Native)

---

**Made with ❤️ by developers for developers**

⭐ Star this repo if you find it helpful!

[Report Bug](https://github.com/Remene8/password-checker/issues)
• [Request Feature](https://github.com/Remene8/password-checker/issues)
• [Documentation](https://github.com/Remene8/password-checker/wiki)