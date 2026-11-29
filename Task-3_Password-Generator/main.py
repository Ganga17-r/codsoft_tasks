import random
import string

while True:
    try:
        length = int(input("How long should the password be? "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if length < 4:
        print("Password must be at least 4 characters.")
        continue

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""
    for i in range(length):
        password += random.choice(characters)

    print("Your password:", password)

    again = input("Generate another? (yes/no): ").lower()
    if again in ("no", "n"):
        print("Thank you!")
        break