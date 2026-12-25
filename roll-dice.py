import random

userinput = 'y'

while (userinput != 'n'):
    userinput = input("Would you like to roll dice (y/n):").lower()

    if (userinput == 'y'):
        dicenumbers = (random.randint(1, 6),  random.randint(1, 6))
        print('new dice:', dicenumbers)
    elif (userinput == 'n'):
        print('thanks for playing!.')
    else:
        print('invalid input!')
