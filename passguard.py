import hashlib
import requests
import getpass
import math
import string
import re
from pathlib import Path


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
        
    entropy = estimate_entropy(password)
    print(f"\nEstimated entropy: {entropy:.1f} bits")

    count = check_breach(password)
    if count is None:
        print("Could not check breaches. Are you offline?")
    elif count > 0:
        print(f"WARNING: found in breaches {count} times. Don't use it.")
    else:
        print("Not found in known breaches.")

    print("\nYour password was not displayed or saved.")


def main():
    print("================================")
    print("     PASSGUARD PASSWORD CHECKER")
    print("================================")

    password = getpass.getpass("Enter a sample password: ")

    check_password(password)


def estimate_entropy(password):
    pool_size = 0

    if any(c.islower() for c in password):
        pool_size += 26

    if any(c.isupper() for c in password):
        pool_size += 26

    if any(c.isdigit() for c in password):
        pool_size += 10

    if any(c in string.punctuation for c in password):
        pool_size += len(string.punctuation)

    if not password or pool_size == 0:
        return 0

    return len(password) * math.log2(pool_size)
entropy_bits = estimate_entropy

def find_patterns(password):
    import re
    text = password.lower()
    found = []
    with open("common.txt") as f:
        words = f.read().lower().split()
    if any(w in text for w in words):
        found.append("Contains a common word")
    rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm",
            "1234567890", "abcdefghijklmnopqrstuvwxyz"]
    if any(r[i:i+4] in text for row in rows
           for r in (row, row[::-1]) for i in range(len(r) - 3)):
        found.append("Contains a keyboard or number sequence")
    if re.search(r"(.)\1\1", text):
        found.append("Has repeated characters")
    if re.search(r"(19|20)\d\d", text):
        found.append("Contains a year")
    return found

def check_breach(password):
    """Return the breach count, or None if the check failed."""
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
    except requests.RequestException:
        return None

    for line in response.text.splitlines():
        found, count = line.split(":")
        if found == suffix:
            return int(count)
    return 0

if __name__ == "__main__":
    main()