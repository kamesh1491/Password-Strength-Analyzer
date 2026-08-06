def password_statistics(password):

    length = len(password)

    uppercase = sum(1 for c in password if c.isupper())

    lowercase = sum(1 for c in password if c.islower())

    digits = sum(1 for c in password if c.isdigit())

    special = sum(1 for c in password if not c.isalnum())

    return {
        "Length": length,
        "Uppercase": uppercase,
        "Lowercase": lowercase,
        "Digits": digits,
        "Special": special
    }