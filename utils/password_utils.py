
import re
import os

class PasswordChecker:
    def __init__(self):
        """Initialize the password checker with common passwords list"""
        self.common_passwords = self._load_common_passwords()
        self.common_words = [
            'love', 'happy', 'star', 'hello', 'world', 'admin', 'user', 
            'test', 'welcome', 'password', 'login', 'master', 'dragon'
        ]
    
    def _load_common_passwords(self):
        """Load common passwords from file"""
        passwords = set()
        file_path = os.path.join('data', 'common_passwords.txt')
        
        # Default list if file doesn't exist
        default_passwords = [
            'password', '123456', '12345678', 'qwerty', 'abc123', 'monkey',
            '1234567', 'letmein', 'trustno1', 'dragon', 'baseball', 'iloveyou',
            'master', 'sunshine', 'ashley', 'bailey', 'passw0rd', 'shadow',
            'superman', 'qazwsx', '123123', 'welcome', 'admin', 'login',
            'princess', 'solo', 'starwars', 'password1', '654321', 'charlie'
        ]
        
        try:
            if os.path.exists(file_path):
                with open(file_path, 'r') as f:
                    passwords = set(line.strip().lower() for line in f if line.strip())
            else:
                passwords = set(default_passwords)
        except Exception:
            passwords = set(default_passwords)
        
        return passwords
    
    def evaluate(self, password):
        """
        Evaluate password strength and return detailed results
        
        Returns:
            dict: Contains score, strength level, feedback, and criteria met
        """
        score = 0
        feedback = []
        criteria = {
            'length': False,
            'uppercase': False,
            'lowercase': False,
            'numbers': False,
            'special': False
        }
        
        # Length check
        pwd_length = len(password)
        if pwd_length >= 8:
            score += 20
            criteria['length'] = True
            if pwd_length >= 12:
                score += 10
            if pwd_length >= 16:
                score += 10
        else:
            feedback.append('Password must be at least 8 characters long')
        
        # Uppercase letters
        if re.search(r'[A-Z]', password):
            score += 15
            criteria['uppercase'] = True
        else:
            feedback.append('Add uppercase letters (A-Z)')
        
        # Lowercase letters
        if re.search(r'[a-z]', password):
            score += 15
            criteria['lowercase'] = True
        else:
            feedback.append('Add lowercase letters (a-z)')
        
        # Numbers
        if re.search(r'\d', password):
            score += 15
            criteria['numbers'] = True
        else:
            feedback.append('Add numbers (0-9)')
        
        # Special characters
        if re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'"\\|,.<>/?`~]', password):
            score += 15
            criteria['special'] = True
        else:
            feedback.append('Add special characters (!@#$%^&*...)')
        
        # Common password check
        if password.lower() in self.common_passwords:
            score = max(0, score - 40)
            feedback.append('⚠️ This is a commonly used password - avoid it!')
        
        # Dictionary word check
        lower_pwd = password.lower()
        if any(word in lower_pwd for word in self.common_words) and pwd_length < 12:
            score -= 10
            feedback.append('Avoid using common dictionary words')
        
        # Repeated characters check
        if re.search(r'(.)\1{2,}', password):
            score -= 10
            feedback.append('Avoid repeated characters (e.g., aaa, 111)')
        
        # Sequential patterns check
        if re.search(r'(?:abc|bcd|cde|123|234|345|456|567|678|789)', password, re.IGNORECASE):
            score -= 10
            feedback.append('Avoid sequential patterns (e.g., abc, 123)')
        
        # Character diversity bonus
        unique_chars = len(set(password))
        if unique_chars > pwd_length * 0.7:
            score += 10
        
        # Cap score between 0 and 100
        score = max(0, min(100, score))
        
        # Determine strength level
        if score < 20:
            strength = 'Very Weak'
            color = 'danger'
        elif score < 40:
            strength = 'Weak'
            color = 'warning'
        elif score < 60:
            strength = 'Medium'
            color = 'info'
        elif score < 80:
            strength = 'Strong'
            color = 'primary'
        else:
            strength = 'Very Strong'
            color = 'success'
        
        # Add positive feedback for strong passwords
        if score >= 80:
            feedback.insert(0, '✓ Excellent! Your password is very strong.')
        elif score >= 60:
            feedback.insert(0, '✓ Good password, but could be stronger.')
        
        return {
            'score': score,
            'strength': strength,
            'color': color,
            'feedback': feedback,
            'criteria': criteria
        }