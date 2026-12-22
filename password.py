import getpass


def check_length(password):
    return len(password) >= 12


def check_lowercase(password):
    return any(char.islower() for char in password)


def check_uppercase(password):
    return any(char.isupper() for char in password)


def check_digits(password):
    return any(char.isdigit() for char in password)


def check_symbols(password):
    return any(not char.isalnum() for char in password)


def check_password(password):
    checks = {
        "At least 12 characters": check_length(password),
        "Lowercase letters": check_lowercase(password),
        "Uppercase letters": check_uppercase(password),
        "Numbers": check_digits(password),
        "Special symbols": check_symbols(password)
    }

    score = sum(checks.values())

    if score <= 2:
        strength = "Weak"
    elif score <= 3:
        strength = "Medium"
    else:
        strength = "Strong"

    print("\n--- PASSGUARD PASSWORD REPORT ---")
    print(f"Score: {score}/5")
    print(f"Strength: {strength}")

    print("\nSecurity checks:")

    for rule, passed in checks.items():
        status = "PASS" if passed else "FAIL"
        print(f"{rule}: {status}")

    print("\nImprovement tips:")

    for rule, passed in checks.items():
        if not passed:
            print(f"- Add {rule.lower()}.")

    if score == 5:
        print("- Excellent! All basic security checks passed.")

    print("\nYour password was not displayed or saved.")


def main():
    print("================================")
    print("     PASSGUARD PASSWORD CHECKER")
    print("================================")

    password = getpass.getpass("Enter a sample password: ")

    check_password(password)


if __name__ == "__main__":
    main()
