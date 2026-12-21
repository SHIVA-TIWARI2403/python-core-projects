"""Password strength analyzer, entropy scorer, and secure password generator."""

import math
import secrets
import string

SPECIAL_CHARACTERS = "!@#$%^&*()-_=+[]{}|;:',.<>?/`~"


def check_password(password: str) -> str:
    """Validate password complexity and return an actionable status message."""
    if len(password) < 8:
        return "❌ Password must be at least 8 characters long."

    if not any(char.isupper() for char in password):
        return "❌ Password must contain at least one uppercase letter."

    if not any(char.islower() for char in password):
        return "❌ Password must contain at least one lowercase letter."

    if not any(char.isdigit() for char in password):
        return "❌ Password must contain at least one digit."

    if not any(char in SPECIAL_CHARACTERS for char in password):
        return "❌ Password must contain at least one special character."

    return "✅ Password is strong."


def evaluate_password(password: str) -> dict:
    """Compute password entropy (bits), strength score (0-100), rating, and improvement tips."""
    tips = []
    pool_size = 0

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in SPECIAL_CHARACTERS for c in password)

    if has_lower:
        pool_size += 26
    else:
        tips.append("Add lowercase letters (a-z).")

    if has_upper:
        pool_size += 26
    else:
        tips.append("Add uppercase letters (A-Z).")

    if has_digit:
        pool_size += 10
    else:
        tips.append("Include numeric digits (0-9).")

    if has_special:
        pool_size += len(SPECIAL_CHARACTERS)
    else:
        tips.append("Include special characters (e.g. !@#$%).")

    if len(password) < 8:
        tips.append("Use at least 8 characters (12+ recommended).")
    elif len(password) < 12:
        tips.append("Consider 12+ characters for higher resistance to brute-force attacks.")

    entropy_bits = round(len(password) * math.log2(pool_size), 2) if pool_size > 0 and password else 0.0

    score = 0
    score += min(len(password) * 3, 40)
    score += 15 if has_lower else 0
    score += 15 if has_upper else 0
    score += 15 if has_digit else 0
    score += 15 if has_special else 0
    score = min(score, 100)

    if score < 45:
        rating = "Weak"
    elif score < 70:
        rating = "Fair"
    elif score < 90:
        rating = "Good"
    else:
        rating = "Strong"

    return {
        "score": score,
        "rating": rating,
        "entropy_bits": entropy_bits,
        "summary": check_password(password),
        "tips": tips,
    }


def generate_strong_password(length: int = 16) -> str:
    """Generate a cryptographically secure random password meeting all complexity rules."""
    if length < 8:
        raise ValueError("Password length must be at least 8 characters.")

    required = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(SPECIAL_CHARACTERS),
    ]
    all_chars = string.ascii_lowercase + string.ascii_uppercase + string.digits + SPECIAL_CHARACTERS
    remaining = [secrets.choice(all_chars) for _ in range(length - len(required))]
    chars = required + remaining
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def main() -> None:
    """Interactive CLI menu for checking or generating passwords."""
    print("🔐 Password Security Toolkit")
    print("1. Check Password Strength")
    print("2. Generate Strong Password")
    choice = input("Choose an option (1/2): ").strip()

    if choice == "2":
        raw_len = input("Desired length (default 16): ").strip()
        length = int(raw_len) if raw_len.isdigit() else 16
        generated = generate_strong_password(max(8, length))
        report = evaluate_password(generated)
        print(f"\nGenerated Password: {generated}")
        print(f"Score: {report['score']}/100 ({report['rating']}) | Entropy: {report['entropy_bits']} bits")
    else:
        password = input("Enter your password: ")
        report = evaluate_password(password)
        print(report["summary"])
        print(f"Score: {report['score']}/100 ({report['rating']}) | Entropy: {report['entropy_bits']} bits")
        if report["tips"]:
            print("Tips:")
            for tip in report["tips"]:
                print(f"  - {tip}")


if __name__ == "__main__":
    main()
