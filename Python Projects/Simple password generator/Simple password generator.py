# Simple password generator 

import random
import string

def generate(length=12, use_punctuation=True):
    """Generate a random password."""
    chars = string.ascii_letters + string.digits
    if use_punctuation:
        chars += string.punctuation
    # Build password by choosing random characters
    return ''.join(random.choice(chars) for _ in range(length))

def main():
    try:
        length = int(input("Password length (8-32, default 12): ") or 12)
    except ValueError:
        length = 12
    use_punct = input("Include punctuation? (y/n, default y): ").strip().lower() != 'n'
    pw = generate(length, use_punct)
    print("Generated password:", pw)

if __name__ == "__main__":
    main()