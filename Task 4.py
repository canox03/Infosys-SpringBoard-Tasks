import string

def check_password_strength(password):
    if len(password) < 8:
        return "Weak"

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*" for c in password)

    score = sum([has_upper, has_lower, has_digit, has_special])

    if score == 4:
        return "Strong"
    elif score >= 2:
        return "Medium"
    else:
        return "Weak"


# ---------------- Example Usage ----------------

passwords = ["Pass123!", "password", "Pa1!", "StrongPass9$"]

for pwd in passwords:
    print(pwd, "→", check_password_strength(pwd))
