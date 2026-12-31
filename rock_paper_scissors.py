import random
# Ask user option.
# 1. Rock 2. Paper 3. Scissor.
#


def PrintOption(option):
    if (option == 1):
        print('Computer selected Rock!')
    elif (option == 2):
        print('Computer selected Paper!')
    else:
        print('Computer selected Scissors!')


while True:
    while (True):
        user_option = input(
            'Select Rock, Paper or Scissors : (r/p/s) :').lower()

        if (user_option != 'r' and user_option != 'p' and user_option != 's'):
            print('Invalid Option!')
        else:
            # Let computer generate one of three.
            computer_generated_option = random.randint(1, 3)

            if (user_option == 'r'):
                user_chosen_option = 1
            elif user_option == 'p':
                user_chosen_option = 2
            else:
                user_chosen_option = 3

            # print(f'computer option, {computer_generated_option}')

            # Compare user option and computer option and see who wins. Display message accordingly.
            if (computer_generated_option == user_chosen_option):
                print("You think alike!. Oops!")
            elif user_chosen_option == 1 and (computer_generated_option == 2):
                PrintOption(computer_generated_option)
                # if user looses, ask for next option, continue the process
                print("You loose!")
            elif user_chosen_option == 1 and (computer_generated_option == 3):
                PrintOption(computer_generated_option)
                print("You win!")
                break
            elif user_chosen_option == 2 and (computer_generated_option == 3):
                PrintOption(computer_generated_option)
                print("You loose!")
            elif user_chosen_option == 2 and (computer_generated_option == 1):
                PrintOption(computer_generated_option)
                print("You win!")
                break
            elif user_chosen_option == 3 and (computer_generated_option == 1):
                PrintOption(computer_generated_option)
                print("You loose!")
            elif user_chosen_option == 3 and (computer_generated_option == 2):
                PrintOption(computer_generated_option)
                print("You win!")
                break

    playagain = ''
    # if computer looses. ask whether user wants to play again
    while (True):
        playagain = input('Play again? (y/n): ').lower()
        if (playagain != 'y' and playagain != 'n'):
            print('Invalid Option')
        else:
            break

    if (playagain == 'n'):
        print('Thank you for playing!. ')
        break
