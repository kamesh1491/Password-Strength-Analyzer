from analyzer import analyze_password
from dictionary_attack import dictionary_attack
from bruteforce import brute_force_estimate
from suggestions import password_suggestions
from entropy import calculate_entropy
from statistics import password_statistics
from hashing import generate_hash
from password_generator import generate_password
from report import generate_report

print("====================================")
print("     PASSWORD SECURITY TOOL")
print("====================================")

print("1. Analyze Password")
print("2. Generate Password")
print("3. Exit")

choice = input("\nEnter your choice: ")

# ---------------- OPTION 1 ----------------

if choice == "1":

    password = input("\nEnter your password: ")

    score, strength = analyze_password(password)

    found, attempts = dictionary_attack(password)

    crack_time = brute_force_estimate(password)

    entropy = calculate_entropy(password)

    stats = password_statistics(password)

    password_hash = generate_hash(password)

    suggestions = password_suggestions(password)

    print("\n========== PASSWORD SECURITY ANALYSIS ==========")

    print("\n----- PASSWORD ANALYSIS -----")
    print("Score :", score)
    print("Strength :", strength)
    print("Entropy :", entropy, "bits")

    print("\n----- PASSWORD STATISTICS -----")
    print("Length :", stats["Length"])
    print("Uppercase Letters :", stats["Uppercase"])
    print("Lowercase Letters :", stats["Lowercase"])
    print("Digits :", stats["Digits"])
    print("Special Characters :", stats["Special"])

    print("\n----- DICTIONARY ATTACK -----")
    if found:
        print("Password Found in Dictionary")
        print("Attempts :", attempts)
    else:
        print("Password Not Found")

    print("\n----- BRUTE FORCE ESTIMATION -----")
    print("Estimated Result :", crack_time)

    print("\n----- PASSWORD SUGGESTIONS -----")
    for suggestion in suggestions:
        print("- " + suggestion)

    print("\n----- SHA-256 HASH -----")
    print(password_hash)

    generate_report(
        password,
        password_hash,
        score,
        strength,
        entropy,
        stats,
        found,
        attempts,
        crack_time,
        suggestions
    )

    print("\nReport saved successfully in report.txt")

# ---------------- OPTION 2 ----------------

elif choice == "2":

    length = int(input("Enter password length : "))

    password = generate_password(length)

    print("\nGenerated Password")
    print("----------------------------")
    print(password)

# ---------------- OPTION 3 ----------------

elif choice == "3":

    print("Thank You!")

else:

    print("Invalid Choice")