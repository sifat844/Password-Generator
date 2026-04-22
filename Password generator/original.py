#This a program for generating a random password and check the strength
# of your password

import random
import string



def generate(length, use_symbols, use_upper, use_lower, use_digits):
    char=""

    if use_upper:
        char += string.ascii_uppercase
    if use_lower:
        char += string.ascii_lowercase
    if use_digits:
        char += string.digits
    if use_symbols:
        char += string.punctuation

    if char == "":
        return None

    password = ""
    for i in range(length):
        password += random.choice(char)
    return password


def strength_check(password):

    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_symbol = any(char in string.punctuation for char in password)

    score=0

    if len(password)>=8:
        score +=1

    if len(password)>=12:
        score +=1

    if has_upper:
        score +=1
    if has_lower:
        score +=1
    if has_digit:
        score +=1
    if has_symbol:
        score +=1

    score_percentage= (score/6)*100

    if score_percentage >= 70:
        return "You have a strong password"
    if score_percentage >= 50:
        return "You have a moderate password"
    if score_percentage >= 30:
        return "You have a weak password"
    else:
        return "You have a really weak password"



def main():

      while True:
        print("This is a password generator")
        print("\n-----------------Main Menu-----------------")
        print(" option 1 : Generate password ")
        print(" option 2 : Check password strength")
        print(" option 3 : Exit")
        print("-------------------------------------------")

        option= input("Choose an option (1/2/3): ")

        while option != "1" and option != "2" and option != "3":
            print("Invalid choice. Please chose from 1/2/3")
            option = input("Choose an option (1/2/3): ")

        option =int(option)

        if option == 1:
            print("Need details for password generation")

            while True:
                try:
                    length= int(input("Length of password:"))
                    break
                except ValueError:
                    print("Please enter a valid number.")


            use_symbols = input("Does the password have symbols? (y/n): ").lower()
            if use_symbols == "y":
                use_symbols = True
            else :
                use_symbols = False

            use_upper = input("Does the password have uppercase? (y/n): ").lower()

            if use_upper == "y":
                use_upper = True
            else:
                use_upper = False

            use_lower = input("Does the password have lowercase? (y/n): ").lower()
            if use_lower == "y":
                use_lower = True
            else:
                use_lower = False

            use_digits = input("Does the password have digits? (y/n): ").lower()

            if use_digits == "y":
                use_digits = True
            else :
                use_digits = False

            print(generate(length, use_symbols, use_upper, use_lower, use_digits))

        elif option == 2:
            password=input("Enter password: ")
            print(strength_check(password))

        elif option == 3:
            print("See you later!")
            break

        again = input("Do you want to continue? (y/n): ").lower()
        if again == "y":
            continue
        else:
            print("See you later!")
            break

if __name__ == "__main__":

    main()

