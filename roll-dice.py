import random

userinput = 'y'

while userinput == 'y':
    userinput = input("Would you like to roll dice (y/n):")

    if (userinput == 'y'):
        dicenumbers = (random.randint(1, 6),  random.randint(1, 6))
        print('new dice:', dicenumbers)
    else:
        print('thanks for playing!.')
