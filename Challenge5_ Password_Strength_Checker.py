def check_password_strength(password):
    # Initialize rule flags
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    special_chars = "@#$%&*"

    # Rule 1: Check length
    if len(password) < 8:
        return "Weak Password"

    # Rule 2–5: Check each character
    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        elif ch in special_chars:
            has_special = True

    # Final evaluation
    if has_upper and has_lower and has_digit and has_special:
        return "Strong Password"
    else:
        return "Weak Password"


# -----------------------------
# Main Program
# -----------------------------
password = input("Enter your password: ")
print(check_password_strength(password))
