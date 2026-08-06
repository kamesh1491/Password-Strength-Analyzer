def analyze_password(password):

    score = 0

    if len(password) >= 8:
        score += 20

    has_upper = any(c.isupper() for c in password)
    if has_upper:
        score += 20

    has_lower = any(c.islower() for c in password)
    if has_lower:
        score += 20

    has_digit = any(c.isdigit() for c in password)
    if has_digit:
        score += 20

    has_special = any(not c.isalnum() for c in password)
    if has_special:
        score += 20

    if score >= 80:
        strength = "Strong"
    elif score >= 50:
        strength = "Medium"
    else:
        strength = "Weak"

    return score, strength