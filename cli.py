import sys
import getpass
from utils.password_utils import PasswordChecker

class PasswordCheckerCLI:
    def __init__(self):
        self.checker = PasswordChecker()
        self.colors = {
            'red': '\033[91m',
            'yellow': '\033[93m',
            'green': '\033[92m',
            'blue': '\033[94m',
            'cyan': '\033[96m',
            'magenta': '\033[95m',
            'reset': '\033[0m',
            'bold': '\033[1m',
            'underline': '\033[4m'
        }
    
    def print_banner(self):
        """Print welcome banner"""
        banner = f"""
{self.colors['cyan']}{self.colors['bold']}
╔══════════════════════════════════════════════════════════╗
║         PASSWORD STRENGTH CHECKER CLI v1.0              ║
║              Secure Your Digital Life                    ║
╚══════════════════════════════════════════════════════════╝
{self.colors['reset']}
"""
        print(banner)
    
    def get_strength_color(self, score):
        """Get color based on password strength score"""
        if score < 20:
            return self.colors['red']
        elif score < 40:
            return self.colors['yellow']
        elif score < 60:
            return self.colors['magenta']
        elif score < 80:
            return self.colors['blue']
        else:
            return self.colors['green']
    
    def print_progress_bar(self, score):
        """Print a visual progress bar for password strength"""
        bar_length = 50
        filled_length = int(bar_length * score / 100)
        bar = '█' * filled_length + '░' * (bar_length - filled_length)
        color = self.get_strength_color(score)
        print(f"\n{color}{bar}{self.colors['reset']} {score}/100")
    
    def print_criteria(self, criteria):
        """Print criteria checklist with colors"""
        print(f"\n{self.colors['bold']}Password Requirements:{self.colors['reset']}")
        checks = [
            ('length', 'At least 8 characters'),
            ('uppercase', 'Contains uppercase letters (A-Z)'),
            ('lowercase', 'Contains lowercase letters (a-z)'),
            ('numbers', 'Contains numbers (0-9)'),
            ('special', 'Contains special characters (!@#$%...)')
        ]
        
        for key, description in checks:
            if criteria[key]:
                print(f"  {self.colors['green']}✓{self.colors['reset']} {description}")
            else:
                print(f"  {self.colors['red']}✗{self.colors['reset']} {description}")
    
    def print_feedback(self, feedback, strength):
        """Print feedback messages"""
        if feedback:
            print(f"\n{self.colors['bold']}Feedback & Suggestions:{self.colors['reset']}")
            for i, message in enumerate(feedback, 1):
                if '✓' in message:
                    print(f"  {self.colors['green']}{message}{self.colors['reset']}")
                elif '⚠️' in message:
                    print(f"  {self.colors['yellow']}{message}{self.colors['reset']}")
                else:
                    print(f"  {self.colors['cyan']}•{self.colors['reset']} {message}")
    
    def check_password(self, password, show_password=False):
        """Check password and display results"""
        result = self.checker.evaluate(password)
        
        # Clear screen (optional)
        # print('\033[2J\033[H')
        
        print("\n" + "="*60)
        if show_password:
            print(f"{self.colors['bold']}Password:{self.colors['reset']} {password}")
        else:
            print(f"{self.colors['bold']}Password:{self.colors['reset']} {'*' * len(password)}")
        
        # Strength indicator
        color = self.get_strength_color(result['score'])
        print(f"{self.colors['bold']}Strength:{self.colors['reset']} {color}{result['strength']}{self.colors['reset']}")
        
        # Progress bar
        self.print_progress_bar(result['score'])
        
        # Criteria checklist
        self.print_criteria(result['criteria'])
        
        # Feedback
        self.print_feedback(result['feedback'], result['strength'])
        
        print("="*60 + "\n")
    
    def interactive_mode(self):
        """Run in interactive mode"""
        self.print_banner()
        print(f"{self.colors['cyan']}Interactive Mode - Check multiple passwords{self.colors['reset']}")
        print(f"{self.colors['yellow']}Type 'quit' or 'exit' to stop{self.colors['reset']}\n")
        
        while True:
            try:
                password = getpass.getpass(f"{self.colors['bold']}Enter password to check (hidden): {self.colors['reset']}")
                
                if password.lower() in ['quit', 'exit', 'q']:
                    print(f"\n{self.colors['green']}Thank you for using Password Strength Checker!{self.colors['reset']}")
                    break
                
                if not password:
                    print(f"{self.colors['red']}Error: Password cannot be empty{self.colors['reset']}\n")
                    continue
                
                # Ask if user wants to see password
                show = input(f"Show password in results? (y/n): {self.colors['reset']}").lower() == 'y'
                
                self.check_password(password, show_password=show)
                
            except KeyboardInterrupt:
                print(f"\n\n{self.colors['green']}Goodbye!{self.colors['reset']}")
                break
            except Exception as e:
                print(f"{self.colors['red']}Error: {str(e)}{self.colors['reset']}\n")
    
    def single_check_mode(self, password, show_password=False):
        """Check a single password"""
        self.print_banner()
        self.check_password(password, show_password=show_password)
    
    def batch_mode(self, passwords_file):
        """Check passwords from a file"""
        self.print_banner()
        print(f"{self.colors['cyan']}Batch Mode - Checking passwords from file{self.colors['reset']}\n")
        
        try:
            with open(passwords_file, 'r') as f:
                passwords = [line.strip() for line in f if line.strip()]
            
            print(f"Found {len(passwords)} passwords to check\n")
            
            for i, password in enumerate(passwords, 1):
                print(f"\n{self.colors['bold']}[{i}/{len(passwords)}]{self.colors['reset']}")
                self.check_password(password, show_password=False)
                
        except FileNotFoundError:
            print(f"{self.colors['red']}Error: File '{passwords_file}' not found{self.colors['reset']}")
        except Exception as e:
            print(f"{self.colors['red']}Error: {str(e)}{self.colors['reset']}")

def print_help():
    """Print usage help"""
    help_text = """
Usage: python cli.py [OPTIONS]

Options:
    -h, --help              Show this help message
    -i, --interactive       Run in interactive mode (default)
    -p, --password PASSWORD Check a specific password
    -f, --file FILE         Check passwords from a file (one per line)
    -s, --show             Show password in output (use with -p)

Examples:
    python cli.py                          # Interactive mode
    python cli.py -i                       # Interactive mode
    python cli.py -p "MyP@ssw0rd"         # Check single password
    python cli.py -p "MyP@ssw0rd" -s      # Check and show password
    python cli.py -f passwords.txt        # Batch check from file

Security Note:
    When using -p option, your password may be visible in command history.
    Use interactive mode for better security.
"""
    print(help_text)

def main():
    """Main CLI entry point"""
    cli = PasswordCheckerCLI()
    
    # Parse command line arguments
    args = sys.argv[1:]
    
    if not args or '-i' in args or '--interactive' in args:
        # Interactive mode (default)
        cli.interactive_mode()
    
    elif '-h' in args or '--help' in args:
        # Show help
        print_help()
    
    elif '-p' in args or '--password' in args:
        # Single password check
        try:
            idx = args.index('-p') if '-p' in args else args.index('--password')
            if idx + 1 < len(args):
                password = args[idx + 1]
                show_password = '-s' in args or '--show' in args
                cli.single_check_mode(password, show_password=show_password)
            else:
                print("Error: No password provided")
                print_help()
        except (ValueError, IndexError):
            print("Error: Invalid arguments")
            print_help()
    
    elif '-f' in args or '--file' in args:
        # Batch mode
        try:
            idx = args.index('-f') if '-f' in args else args.index('--file')
            if idx + 1 < len(args):
                filename = args[idx + 1]
                cli.batch_mode(filename)
            else:
                print("Error: No file provided")
                print_help()
        except (ValueError, IndexError):
            print("Error: Invalid arguments")
            print_help()
    
    else:
        print("Error: Unknown option")
        print_help()

if __name__ == '__main__':
    main()
