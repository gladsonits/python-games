import random

# Generate a Random Number
computerNumber = random.randint(1, 100)

# Get a number / check if the number is valid - else print message
while (True):
    userInput = input("Guess a number between 1 to 100: ")
    bvalid = False
    try:
        number = int(userInput)

        if number == computerNumber:
            print("Congrats!")
            break
        elif number > computerNumber:
            print("Too high!")
        else:
            print("Too low!.")
    except ValueError:
        print("Invalid input. Please enter a whole number.")
