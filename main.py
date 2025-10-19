import random

print("Welcome to Number Guessing Game\n")
user_name = input("Before starting game enter yor name: ")
print("\n Now Let's starts the 'Game'\n")


second_value_number = len(user_name) * 100

random_number = random.randint(1, second_value_number)

while True:
    user_guess = int(input("Enter your guess: "))

    if user_guess == random_number:
        print("Congratulations! You win this game.")
        exit
    elif user_guess > random_number and user_guess < (second_value_number + 1) :
        print("Secreat number is below than your guess")
        exit
    elif user_guess > 0 and user_guess < random_number :
        print("Secreat number is above than your guess")
        exit
    else:
        print("Enter valid number!")