import re

common_passwords = [
    "123456",
    "password",
    "qwerty",
    "abc123",
    "admin"
]

while True:
    password = input("Enter your password: ")
    
    suggestions = []
    score = 0

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Password must contain at least 8 characters")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter")

    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter")

    # Number check
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add at least one number")

    # Special character check
    if re.search(r"[!@#$%^&*]", password):
        score += 1
    else:
        suggestions.append("Add at least one special character")

    # Common password check
    if password.lower() in common_passwords:
        suggestions.append("Do not use common passwords")

    # Final result
    if len(suggestions) == 0:
        print("Password is Strong")
        print("Password accepted")
        break
    else:
        print("\nPassword is Weak")
        print("Rewrite password. Requirements not satisfied:")
        for item in suggestions:
            print("-", item)
        print()
