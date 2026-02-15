"""
The program's name: Dice Rolling Terms
Name: Riddhi 
The purpose of the program: to roll 2 dice and print the correct term for the outcome 
Starter code: None
Date: February 15, 2026
"""

import random
play = True
while play:
    die1 = random.randint(1,6)
    die2 = random.randint(1,6)
    total = die1 + die2

    print("Die 1: ", die1)
    print("Die 2: ", die2)
    print("Total: ", total)

    #Determine the term
    if die1 == 1 and die2 == 1:
        print("Snake Eyes")

    elif (die1 == 1 and die2 == 2) or (die1 == 2 and die2 == 1):
        print("Ace Caught a Deuce")
    
    elif die1 == 2 and die2 == 2:
        print("Little Joe from Kokomo")

    elif total == 5:
        print("Little Phoebe")

    elif die1 == 3 and die2 == 3:
        print("Jimmy Hicks from the Sticks")

    elif (die1 == 6 and die2 == 1) or (die1 == 1 and die2 ==6):
        print("Six ace")

    elif die1 == 4 and die2 == 4:
        print("Eighter from Decatur")

    elif total == 9:
        print("Nina from Pasadena")

    elif die1 == 5 and die2 == 5:
        print("Puppy Paws")

    elif (die1 == 6 and die2 == 5) or (die1 == 5 and die2 == 6):
        print("Six Five no Jive")

    elif die1 == 6 and die2 == 6:
        print("Boxcars") 
    
    else:
        print("No special term")

    again = input("Do you want to roll again? (y/n): ")
    if again.lower() != "y":
        print("Thank you for playing!")
        break
