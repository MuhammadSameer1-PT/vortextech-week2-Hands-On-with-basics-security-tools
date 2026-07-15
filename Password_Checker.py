import string

# List of common weak passwords
common_passwords = [
    "123456",
    "password",
    "qwerty",
    "abc123",
    "admin",
    "welcome",
    "letmein"
]

def check_password_strength(password):
    score = 0
    feedback = []

    # Check if password is common
    if password.lower() in common_passwords:
        print("\nPassword Strength: VERY WEAK")
        print("Reason: This is a commonly used password.")
        return

    # Length Check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    # Uppercase Check
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Add an uppercase letter.")

    # Lowercase Check
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Add a lowercase letter.")

    # Number Check
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Add a number.")

    # Special Character Check
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        feedback.append("Add a special character.")

    # Password Rating
    if score <= 2:
        strength = "WEAK"
    elif score == 3 or score == 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    print(f"\nPassword Strength: {strength}")

    if feedback:
        print("Suggestions:")
        for item in feedback:
            print(f"- {item}")
    else:
        print("Excellent! Your password meets all security requirements.")

# Main Program
password = input("Enter your password: ")
check_password_strength(password) 