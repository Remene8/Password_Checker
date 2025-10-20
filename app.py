from flask import Flask, render_template, request, jsonify
from utils.password_utils import PasswordChecker

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'

# Initialize password checker
password_checker = PasswordChecker()

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check_password():
    """Check password strength via form submission"""
    password = request.form.get('password', '')
    
    if not password:
        return render_template('index.html', error='Please enter a password')
    
    result = password_checker.evaluate(password)
    return render_template('index.html', result=result, password_length=len(password))

@app.route('/api/check', methods=['POST'])
def api_check_password():
    """API endpoint for AJAX requests"""
    data = request.get_json()
    password = data.get('password', '')
    
    if not password:
        return jsonify({'error': 'No password provided'}), 400
    
    result = password_checker.evaluate(password)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
