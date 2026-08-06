from datetime import datetime

def generate_report(password, password_hash, score, strength,
                    entropy, stats, found, attempts,
                    crack_time, suggestions):

    now = datetime.now()

    date = now.strftime("%d-%m-%Y")
    time = now.strftime("%I:%M:%S %p")

    masked_password = "*" * len(password)

    with open("report.txt", "w") as file:

        file.write("=========================================\n")
        file.write("      PASSWORD SECURITY REPORT\n")
        file.write("=========================================\n\n")

        file.write(f"Date : {date}\n")
        file.write(f"Time : {time}\n\n")

        file.write(f"Password : {masked_password}\n")
        file.write(f"SHA-256 Hash : {password_hash}\n\n")

        file.write(f"Score : {score}\n")
        file.write(f"Strength : {strength}\n")
        file.write(f"Entropy : {entropy} bits\n\n")

        file.write("Password Statistics\n")
        file.write("------------------------------\n")
        file.write(f"Length : {stats['Length']}\n")
        file.write(f"Uppercase Letters : {stats['Uppercase']}\n")
        file.write(f"Lowercase Letters : {stats['Lowercase']}\n")
        file.write(f"Digits : {stats['Digits']}\n")
        file.write(f"Special Characters : {stats['Special']}\n\n")

        file.write("Dictionary Attack\n")
        file.write("------------------------------\n")

        if found:
            file.write("Status : Password Found\n")
            file.write(f"Attempts : {attempts}\n\n")
        else:
            file.write("Status : Password Not Found\n\n")

        file.write("Brute Force Estimation\n")
        file.write("------------------------------\n")
        file.write(f"{crack_time}\n\n")

        file.write("Password Suggestions\n")
        file.write("------------------------------\n")

        for suggestion in suggestions:
            file.write(f"- {suggestion}\n")

        file.write("\n=========================================\n")