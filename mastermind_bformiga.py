"""
Description:
    This program runs the game Code Breakers. It shows the menu, rules,
    the game, can save and load files, and can quit based on user input.
"""

import random as r
import datetime
import csv

# Function to display the initial text
def display_intro():

    print("Will you be able to break this lock in 10 moves or less?")
    print()

# Function for the menu 
def get_menu():

    print("Menu:")
    print("  1: Rules")
    print("  2: New Game")
    print("  3: Load Game")
    print("  4: Quit")

    choice = input("Choice: ")

    # Input validation for the choice
    while choice not in ['1','2','3','4']:
        print("Please enter 1, 2, 3, or 4.")
        print("Menu:")
        print("  1: Rules")
        print("  2: New Game")
        print("  3: Load Game")
        print("  4: Quit")
        choice = input("Choice: ")

    return int(choice)

# Function to display the rules text
def display_rules():
    print()
    print("Code Breakers Rules:")
    print("1. You get 10 guesses to break the lock.")
    print("2. Guess the correct code to win the game.")
    print("3. Codes can be either 4, 5, or 6 digits in length.")
    print("4. Codes can only contain digits 0, 1, 2, 3, 4, and 5.")
    print("5. Clues for each guess are given by a number of red and white pins.")
    print("   a. The number of red pins in the R column indicates the number of digits")
    print("      in the correct location.")
    print("   b. The number of white pins in the W column indicates the number of")
    print("      digits in the code, but in the wrong location.")
    print("   c. Each digit of the solution code or guess is only counted once in the")
    print("      red or white pins.")
    print()

# Solution generation function
def generate_solution(min, max):

    length = r.randint(min, max)
    solution = ''

    for i in range(length):

        random = r.randint(0, 5)
        random = str(random)
        solution += random
    
    return solution

# Game function
def game(solution, guess_num, guess, l_red, l_white, index, guess_ct):
    
    # Initializing values
    length = len(solution) # Length of the solution
    board_length = ' o ' * 6 # Empty board format
    extra_o = ' o ' * (6 - length) # Extra o for format of solution
    f_solution = '  '.join(solution) + ' ' + extra_o # Solution Format

    
    # Looping for the amount of 10 guesses
    while guess_ct != -1:
        print("+------------------+-----+")
        
        # Printing for solution board
        if solution == guess[index] or guess_ct == 0:
            print(f"| {f_solution}| R W |")

        # Printing the top board with solution hidden
        else:
            print(f"|{board_length}| R W |")

        print("+------------------+-----+")

        # Printing the updated empty board
        empty_board = guess_ct
        for j in range(empty_board):

            print(f"|{board_length}| 0 0 |")

        # Printing the board with the known guesses
        for k in range(10):
            if guess[k] != '':
                 
                extra_o_guess = ' o ' * (6 - len(guess[k])) # Formatting the board to the right length

                it_guess = '  '.join(guess[k]) + ' ' + extra_o_guess
                print(f"| {it_guess}| {l_red[k]} {l_white[k]} |")
        print("+------------------+-----+")

        # If the user succeeded
        if guess[index] == solution:
            print("Congratulations, you broke the lock!")
            return('success')
        
        # If the user ran out of guesses
        if guess_ct == 0:
            print("OH, NO! You are out of tries! You have failed")
            print()
            return('fail')
        
        # Dont change index if it is the first time through loop
        if guess_ct != 10 and guess_num != 'wq':
            index -= 1

        # Getting the guess
        guess_num = input("What is your guess (q to quit, wq to save and quit): ")

        # Input validation
        validation = 0
        while validation == 0:
             
            valid = 0
            quit_check = guess_num.lower()

            # Quitting the game
            if quit_check == 'q':
                    print("Ending Game.")
                    return()
            
            # Saving and quitting
            if quit_check == 'wq':
                
                saved = save_file(solution, guess_num, guess, l_red, l_white, index, guess_ct)

                # To continue the game
                if saved == 'c':
                    break

                return()
            
            # Checking if it is less than four digits
            if (len(guess_num) < 4):
                print(f'''Your guess was "{guess_num}". This is too short.''')
                print(f"Guess lengths must be between 4 and 6.")
                
                valid += 1
            
            # Checking if it is more than 6 digits
            elif (len(guess_num) > 6):
                print(f'''Your guess was "{guess_num}". This is too long.''')
                print(f"Guess lengths must be between 4 and 6.")
                valid += 1

            # Checking if it is the valid digits
            elif guess_num.isdigit():

                if ('6' in guess_num) or ('7' in guess_num) or ('8' in guess_num) or ('9' in guess_num):
                    print(f'''Your guess was "{guess_num}". It must be only numbers 0 through 5.''')
                    valid += 1
            
            # Checking if it is a number
            elif not guess_num.isdigit():
                print(f'''Your guess was "{guess_num}". It must be only numbers!''')
                valid += 1
            
            # Retry the guess
            if valid > 0:
                guess_num = input("What is your guess (q to quit, wq to save and quit): ")

            # Move on from input validation
            if valid == 0:
                 validation += 1
        
        # Putting the guess into the guess list
        if guess_num.isnumeric():
            guess[index] = guess_num

        # Pin Check
        l_solution = list(solution)
        l_guess = list(guess_num)

        # Initializing pin
        red = 0
        white = 0
        white_list_g = []
        white_list_s = []

        # Looping for the length of the guess
        for l in range(len(guess_num)):

            if l < len(l_solution):
                
                # If the digit matches
                if l_guess[l] == l_solution[l]:
                    red += 1
                
                # Append it to a new list if it does not match
                else:
                    white_list_g.append(l_guess[l])
                    white_list_s.append(l_solution[l])

            # Appending if the solution length is too long
            else:
                white_list_g.append(l_guess[l])

        # Checking for the white pin
        for l in range(len(white_list_g)):
            
            if white_list_g[l] in white_list_s:

                white += 1
                white_list_s.remove(white_list_g[l])

        # Adding to the current list the index values
        l_red[index] = red
        l_white[index] = white

        # Subtracting the number of guesses
        if guess_num != 'wq':
            guess_ct -= 1

# Function to save the file
def save_file(solution, guess_num, guess, l_red, l_white, index, guess_ct):

    # Displaying the 3 files
    display_files()
    
    # Which file
    overwrite = input("What save would you like to overwrite (1, 2, 3, or c to cancel): ")
    overwrite = overwrite.lower()

    # Input validation for overwriting
    if overwrite in ['1', '2', '3', 'c']:
        valid = 1
    else:
        valid = 0

    while valid == 0:
        print("That is an invalid selection.")
        overwrite = input("What save would you like to overwrite (1, 2, 3, or c to cancel): ")
        overwrite = overwrite.lower()

        if overwrite in ['1', '2', '3', 'c']:
            valid = 1
        else:
            valid = 0
    
    # Validation for a valid name
    if overwrite != 'c':
        
        while True:
            name = input("What is your name (no special characters): ")
            name_split = name.split()
            
            name_check=''
            for part in name_split:
                name_check = name_check+part

            if name_check.isalpha():
                break
            else:
                print("That is an invalid name.")
    
        # Saving the file with the name and date
        print(f"Game saved in slot {overwrite} as {name}.")
        date = datetime.datetime.now().isoformat(timespec="seconds")
        save_format = (f"{name} - Time: {date}\n")

        # Saving important variables for the game
        solution = str(solution) + '\n'
        guess_num = str(guess_num) + '\n'
        guess = str(guess) + '\n'
        l_red = str(l_red) + '\n'
        l_white = str(l_white) + '\n'
        index = str(index) + '\n'
        guess_ct = str(guess_ct) + '\n'

    # Writing in the files
    if overwrite == '1':
        with open("save_one.txt", 'w') as f:
            f.write(save_format)
            f.write(solution)
            f.write(guess_num)
            f.write(guess) 
            f.write(l_red)
            f.write(l_white) 
            f.write(index)
            f.write(guess_ct)
        
    elif overwrite == '2':
        with open("save_two.txt", 'w') as f:
            f.write(save_format)
            f.write(solution)
            f.write(guess_num)
            f.write(guess) 
            f.write(l_red)
            f.write(l_white) 
            f.write(index)
            f.write(guess_ct)
    
    elif overwrite == '3':
        with open("save_three.txt", 'w') as f:
            f.write(save_format)
            f.write(solution)
            f.write(guess_num)
            f.write(guess) 
            f.write(l_red)
            f.write(l_white) 
            f.write(index)
            f.write(guess_ct)

    # Finalizing print statements
    elif overwrite == 'c':
        print("cancelled")
    
    if overwrite != 'c':
        print("Ending Game.")
    
    return(overwrite)

# Displaying file information
def display_files():

    print("Files:")

    # If the file exists, display the file otherwise display empty
    try:
        with open("save_one.txt", 'r') as f:

            one_txt = f.readlines()
            print(f" 1: {one_txt[0].strip('\n')}")
    except:
        print(" 1: empty")

    try:
        with open("save_two.txt", 'r') as f:

            two_txt = f.readlines()
            print(f" 2: {two_txt[0].strip('\n')}")
    except:
        print(" 2: empty")

    try:
        with open("save_three.txt", 'r') as f:

            three_txt = f.readlines()
            print(f" 3: {three_txt[0].strip('\n')}")
    except:
        print(" 3: empty")
    
    return()

# Loading game function
def load_game():

    # Displaying files
    display_files()

    # Loop to load a valid file that is written
    while True:

        # Intake choice
        choice = input("What save would you like to load (1, 2, 3, or c to cancel): ")
        choice = choice.lower()

        # Input validation for choice
        while choice not in ['1', '2', '3', 'c']:
            print("That is an invalid selection.")
            choice = input("What save would you like to load (1, 2, 3, or c to cancel): ")
            choice = choice.lower()

        # Cancelling 
        if choice == 'c':
            print("cancelled")
            return(choice)

        # If the file exists, load the file otherwise display empty file
        # Save one file
        if choice == '1':
            try:
                with open("save_one.txt", 'r') as f:
                    one_txt = f.readlines()
                    return(one_txt)   
            except:
                print("That file is empty!")

        # Save two file
        if choice == '2':
            try:
                with open("save_two.txt", 'r') as f:
                    two_txt = f.readlines()
                    return(two_txt)
            except:
                print("That file is empty!")

        # Save three file
        if choice == '3':
            try:
                with open("save_three.txt", 'r') as f:
                    three_txt = f.readlines()
                    return(three_txt)
            except:
                print("That file is empty!")
    
def main():

    # Displaying intro message
    display_intro()

    # Getting menu call
    menu = get_menu()

    # Input validation for 4
    while menu != 4:
        if menu == 1:
            display_rules()
            menu = get_menu()
        
        elif menu == 2:
            min_length = 4
            max_length = 6
            solution = generate_solution(min_length,max_length)

            # Initializing guess and lists for the board
            guess_ct = 10
            guess_num = ''
            guess = ['','','','','','','','','','']
            index = 9
            l_red = ['','','','','','','','','','']
            l_white = ['','','','','','','','','','']

            answer = game(solution, guess_num, guess, l_red, l_white, index, guess_ct)
            menu = get_menu()
            
        
        elif menu == 3:
            load = load_game()

            if load != 'c':
                solution = load[1].strip('\n')
                guess_num = load[2].strip('\n')
                guess = eval(load[3].strip('\n'))
                l_red = eval(load[4].strip('\n'))
                l_white = eval(load[5].strip('\n'))
                index = int(load[6].strip('\n'))
                guess_ct = int(load[7].strip('\n'))

                game(solution, guess_num, guess, l_red, l_white, index, guess_ct)
            
            menu = get_menu()

    if menu == 4: 
            print("Goodbye")

if __name__ == "__main__":
    main()
