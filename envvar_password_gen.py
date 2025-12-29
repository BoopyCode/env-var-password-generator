#!/usr/bin/env python3
# EnvVarPasswordGenerator - Because 'password123' wasn't fooling anyone
# Your passwords should be as unique as your bugs

import secrets
import string
import argparse
import sys

# Because typing is hard, but security breaches are harder
def generate_password(length=32, use_special=True):
    """Generate a password that even you won't remember."""
    # The alphabet of security - now with extra symbols!
    alphabet = string.ascii_letters + string.digits
    if use_special:
        alphabet += string.punctuation
    
    # Using secrets because random.choice() is for casuals
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    
    # Paranoid check: ensure at least one of everything
    if use_special:
        categories = [string.ascii_lowercase, string.ascii_uppercase, 
                     string.digits, string.punctuation]
        for category in categories:
            if not any(c in password for c in category):
                # Oops, got unlucky - try again (this happens 0.0001% of the time)
                return generate_password(length, use_special)
    
    return password

def main():
    """Main function - where the magic (and security) happens."""
    parser = argparse.ArgumentParser(
        description='Generate passwords that will make hackers cry',
        epilog='Remember: If you can remember it, it\'s not secure enough.'
    )
    parser.add_argument('-l', '--length', type=int, default=32,
                       help='Password length (default: 32, because why not?)')
    parser.add_argument('--no-special', action='store_true',
                       help='Disable special characters (not recommended, you rebel)')
    parser.add_argument('-c', '--copy', action='store_true',
                       help='Copy to clipboard (requires pyperclip)')
    parser.add_argument('-e', '--env-format', action='store_true',
                       help='Output as ENV_VAR=password (for your .env files)')
    parser.add_argument('name', nargs='?', default='SECRET_KEY',
                       help='Environment variable name (default: SECRET_KEY)')
    
    args = parser.parse_args()
    
    # Generate that sweet, sweet entropy
    password = generate_password(args.length, not args.no_special)
    
    # Output with style (and security)
    if args.env_format:
        print(f'{args.name}={password}')
    else:
        print(password)
    
    # Optional clipboard magic
    if args.copy:
        try:
            import pyperclip
            pyperclip.copy(password if not args.env_format else f'{args.name}={password}')
            print('\n✅ Password copied to clipboard! (Now go paste it somewhere secure)', 
                  file=sys.stderr)
        except ImportError:
            print('\n⚠️  Install pyperclip for clipboard support: pip install pyperclip', 
                  file=sys.stderr)
    
    # Security tip of the day
    print('\n🔒 Pro tip: Don\'t commit this to git. Seriously.', file=sys.stderr)

if __name__ == '__main__':
    main()