# Cryptographically Secure Password Generator by Skyeep

# WARNING I STILL DO NOT RECOMMEND USING AS ACTUAL PASSWORD GENERATOR

import string
import secrets

print("Welcome to the password generator!!")
print()
length = int(input("How long would you like your password? (ENTER # GREATER THAN 10): "))
char = -1

# Checking answer
if length <= 9:
    print("Number has to be greater than 9")
    length = int(input("How long would you like your password? (ENTER # GREATER THAN 10): "))
elif char <= 0:
    char = int(input("How many special characters?: "))
    if char <= 0:
        print("Number has to be greater than zero")
        char = int(input("How many special characters?: "))
else: 
    pass

# function that generates special characters, ints, strings
characters = ["!", "@", "#", "$", "%", "&"]
pick = [secrets.choice(characters) for _ in range(char)]
bug2 = []
z = 0

for x in range(length - len(pick)):
    bug = secrets.choice(string.ascii_letters + string.digits)
    bug2.append(bug)

    if x == length:
        break

for char in pick:
    random_index = secrets.randbelow(len(bug2) + 1)
    bug2.insert(random_index, char)

password = "".join(bug2)
print()
print(f"Your new password is now {password}")