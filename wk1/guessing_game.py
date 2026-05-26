import random

num = random.randint(1,10)

while True:
    try:
        guess = int(input("Guess a number from 1-10: "))

        if guess == num:
            print("Congrats you won!")
            break
        else:
            print(f"Awww nice try!! The number was {num}.")
            break

    except ValueError:
        print("Invalid input, please enter a valid number")
