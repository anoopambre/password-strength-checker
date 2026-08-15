"""
Password Strength Checker

This program checks the strength of a password based on:
- Minimum length
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters
"""


def check_password_strength(password):
    """Check password requirements and return its strength."""

    length_ok = len(password) >= 8
    uppercase_ok = any(ch.isupper() for ch in password)
    lowercase_ok = any(ch.islower() for ch in password)
    number_ok = any(ch.isdigit() for ch in password)
    special_ok = any(not ch.isalnum() for ch in password)

    score = sum([
        length_ok,
        uppercase_ok,
        lowercase_ok,
        number_ok,
        special_ok
    ])

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, length_ok, uppercase_ok, lowercase_ok, number_ok, special_ok


def main():
    """Run the Password Strength Checker."""

    print("=" * 40)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 40)

    print("\nPassword Requirements:")
    print("- At least 8 characters")
    print("- At least one uppercase letter")
    print("- At least one lowercase letter")
    print("- At least one number")
    print("- At least one special character")

    password = input("\nEnter your password: ")

    if not password:
        print("Error: Password cannot be empty.")
        return

    strength, length_ok, uppercase_ok, lowercase_ok, number_ok, special_ok = \
        check_password_strength(password)

    print("\nPassword Analysis")
    print("-" * 30)
    print("Minimum length (8):", length_ok)
    print("Uppercase letter:   ", uppercase_ok)
    print("Lowercase letter:   ", lowercase_ok)
    print("Number:             ", number_ok)
    print("Special character:  ", special_ok)

    print("\nPassword Strength:", strength)
    print("=" * 40)


if __name__ == "__main__":
    main()