def password_suggestions(password):

    suggestions = []

    if len(password) < 12:
        suggestions.append("Use at least 12 characters.")

    if not any(c.isupper() for c in password):
        suggestions.append("Add at least one uppercase letter.")

    if not any(c.islower() for c in password):
        suggestions.append("Add at least one lowercase letter.")

    if not any(c.isdigit() for c in password):
        suggestions.append("Add at least one number.")

    if not any(not c.isalnum() for c in password):
        suggestions.append("Add at least one special character.")

    common_passwords = [
        "password",
        "123456",
        "admin",
        "password123",
        "hello"
    ]

    if password.lower() in common_passwords:
        suggestions.append("Avoid using common passwords.")

    if not suggestions:
        suggestions.append("Excellent password! No improvements needed.")

    return suggestions