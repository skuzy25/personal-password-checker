# Personal Password Checker
# Stepan Kuznetsov - CYB 125 Final Project
#
# This program checks if a password is strong.
# It also checks if the password has your personal info in it,
# like your name or birth year, because that makes it easy to guess.

import getpass

# Some of the most common passwords. Hackers try these first.
common_passwords = [
    "123456", "123456789", "12345678", "password", "password1",
    "password123", "qwerty", "abc123", "iloveyou", "admin",
    "welcome", "letmein", "monkey", "dragon", "football",
    "baseball", "hockey", "sunshine", "111111", "000000",
]


# Makes the text lowercase and changes swapped characters back to letters.
# For example "P@ssw0rd" becomes "password".
def make_simple(text):
    text = text.lower()
    text = text.replace("0", "o")
    text = text.replace("1", "i")
    text = text.replace("3", "e")
    text = text.replace("4", "a")
    text = text.replace("5", "s")
    text = text.replace("@", "a")
    text = text.replace("$", "s")
    return text


# Rule 1: the password has to be long enough.
# NIST says 15 characters, or 8 if you also use MFA.
def check_length(password, has_mfa):
    if has_mfa:
        minimum = 8
    else:
        minimum = 15

    if len(password) >= minimum:
        print("[PASS] Length: " + str(len(password)) + " characters")
        return True
    else:
        print("[FAIL] Length: only " + str(len(password)) +
              " characters, needs at least " + str(minimum))
        return False


# Rule 2: the password can't be a common password.
def check_common(password):
    if password.lower() in common_passwords or make_simple(password) in common_passwords:
        print("[FAIL] Common: this is a very common password")
        return False
    else:
        print("[PASS] Common: not a common password")
        return True


# Rule 3: the password can't have your personal info in it.
def check_personal(password, personal_info):
    found = []
    for word in personal_info:
        # skip very short words like "17", they match too much
        if len(word) >= 3 and make_simple(word) in make_simple(password):
            found.append(word)

    if len(found) > 0:
        print("[FAIL] Personal: contains your info: " + ", ".join(found))
        return False
    else:
        print("[PASS] Personal: no personal info found")
        return True


# ---- Main program ----

print("=== Personal Password Checker ===")
print("Answer a few questions. Press Enter to skip one.")
print("Nothing you type is saved.")
print()

personal_info = []
questions = ["First name: ", "Last name: ", "Birth year: ",
             "Favorite team: ", "Pet's name: ", "City: "]

for question in questions:
    answer = input(question)
    if answer != "":
        personal_info.append(answer)

mfa = input("Do you use MFA on this account? (y/n): ")
has_mfa = mfa.lower() == "y"

keep_going = "y"
while keep_going.lower() == "y":
    print()
    password = getpass.getpass("Type a password to check (it stays hidden): ")
    print()

    score = 0
    if check_length(password, has_mfa):
        score = score + 1
    if check_common(password):
        score = score + 1
    if check_personal(password, personal_info):
        score = score + 1

    print()
    if score == 3:
        print("Result: STRONG password (3/3)")
    else:
        print("Result: WEAK password (" + str(score) + "/3)")
        print("Tip: try a long passphrase like 'copper lamp river jacket'")

    print()
    keep_going = input("Check another password? (y/n): ")

print("Goodbye!")
