import string

def check_password_strength(password):
    checks = {
        "At least 8 characters": len(password) >= 8,
        "At least one uppercase letter (A-Z)": any(ch.isupper() for ch in password),
        "At least one lowercase letter (a-z)": any(ch.islower() for ch in password),
        "At least one number (0-9)": any(ch.isdigit() for ch in password),
        "At least one special character": any(ch in string.punctuation for ch in password),
    }

    score = sum(checks.values())

    if score == 5:
        strength = "STRONG"
    elif score >= 3:
        strength = "MEDIUM"
    else:
        strength = "WEAK"

    print("\nPassword strength:", strength)
    print(f"Score: {score}/5")

    missing = [name for name, passed in checks.items() if not passed]

    if missing:
        print("\nSuggestions to improve your password:")
        for item in missing:
            print("-", item)
    else:
        print("\nGreat! Your password meets all five checks.")

    if len(password) < 12:
        print("- For better security, consider using 12 or more characters.")

def main():
    print("=== Password Strength Checker ===")
    password = input("Enter a password to check: ")

    if not password:
        print("Password cannot be empty.")
        return

    check_password_strength(password)

if __name__ == "__main__":
    main()
