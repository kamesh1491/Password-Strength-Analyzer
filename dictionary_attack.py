def dictionary_attack(password):

    file = open("wordlist.txt", "r")

    attempts = 0

    for line in file:
        attempts += 1
        if password == line.strip():
            file.close()
            return True, attempts

    file.close()
    return False, attempts