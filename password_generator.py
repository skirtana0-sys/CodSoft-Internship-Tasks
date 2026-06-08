import random

import string



def generate_password(length):

    

    lower = string.ascii_lowercase

    upper = string.ascii_uppercase

    digits = string.digits

    symbols = string.punctuation



    all_characters = lower + upper + digits + symbols



    password = ""



    password += random.choice(lower)

    password += random.choice(upper)

    password += random.choice(digits)

    password += random.choice(symbols)



    for i in range(length - 4):

        password += random.choice(all_characters)



    password_list = list(password)

    random.shuffle(password_list)



    return "".join(password_list)





while True:



    print("\n" + "=" * 50)

    print("      PASSWORD GENERATOR")

    print("=" * 50)



    try:

        length = int(input("Enter Password Length (minimum 4): "))



        if length < 4:

            print("Password length must be at least 4")

            continue



        password = generate_password(length)



        print("\nGenerated Password:")

        print(password)



        if length >= 12:

            print("Strength of Password: Strong")

        elif length >= 8:

            print("Strength of Password: Medium")

        else:

            print("Strength of Password: Weak")



    except ValueError:

        print("Please enter a valid number")

        continue



    again = input("\nGenerate Another Password? (yes/no): ").lower()



    if again != "yes":

        print("Thank You!")

        break