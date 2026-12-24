"""
Number Guess Game

Pick a random number between 1 and 100. If the user's guess is divisible by 7,
pick another number and continue picking new numbers until the random number is
not divisible by 7. ( hint: use a loop! )

Ask the user to guess the number. If the user's guess is higher than the random
number, tell the user the guess is too high. If the user's guess is lower than
the random number, tell the user the guess is too low. If the user guesses the
number, tell the user the guess is correct and stop the game. If the user does
not guess the number, allow the user to keep guessing until the user gets the
right answer.


Write the main part of your program as a loop. If the user guesses the number,
break out of the loop. If the user does not guess the number, continue the loop.

If the user guesses a number that is divisible by 7, tell the user "that is a
very bad number, starting over " and pick another number and continue picking
new numbers until the number is not divisible by 7.

Get a random number:
    n = random.randint(1, 100)

Use the ask_integer function to get the user's guess, like this:
    guess = ask_integer("Guess a number between 1 and 100: ")

The prompts will appear in the terminal at the bottom of the editor window;
this program does not use a GUI.

Note: The prompts and output for your program will be in the terminal.
uid: rZO9PHOt
name: Number Guess
"""

import random

def ask_integer(prompt):
    """Function to ask the user for an integer"""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer!")  

n = random.randint(1, 100)
while n % 7 == 0:
    n = random.randint(1, 100)

while True:
    # Get the user's guess
    guess = ask_integer("Guess an integer between 1 and 100: ") # Pick the random number

    if guess % 7 == 0:
        print("that is a very bad number, starting over") # If the user's guess is divisible by 7, tell the user to start over

        n = random.randint(1, 100)
        while n % 7 == 0:
            n = random.randint(1, 100)   
    elif guess > n:
        print("Your guess is too high.") # If the user's guess is too high, tell the user
        
    elif guess < n:
        print("Your guess is too low.") # If the user's guess is too low, tell the user
        
    else:
        print("Your guess is correct!") # If the user's guess is correct, tell the user and break out of the loop
        break
# Aishini: record was in ONE TRY and I guessed 40 and it was correct!!
           # record was in ONE TRY and I guessed 50 and it was correct!!
           # not a record but I was being funny and I decided to put the numbers in order starting at 1, and I did 1, and then 2, 
           # -> and then it said it was correct! *lol 
           # another case when this happened was when I was doing numbers 1-100 in order and at 23, it said too low,
           # -> then I did 24 and it said my guess was correct!
    # From what I remember, the answers have been (not in order); 40, 47, 45, 1, 36, 50, 2, 24, and any number from 1-100 (inclusive).
