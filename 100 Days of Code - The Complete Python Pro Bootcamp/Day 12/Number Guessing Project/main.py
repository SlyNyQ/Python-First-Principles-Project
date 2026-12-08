# TODO: import and print the logo
import random
from art import *


# TODO: Make a function for making guesses
def make_guess():
    """Make a guess between 1 and 100"""
    user_guess = int(input("Guess a number between 1 and 100: "))
    return user_guess

# TODO: Create a check for when the user guesses
#  wrong or right and whether the guess is too high or too low
def guess_cheker(user_guess,random_number):
    """Check if the user guesses the correct number"""
    if user_guess == random_number:
        print("You got it!")
        print(f"The number was {random_number}")
        start = False
        go_again = input("Do you want to play again? (y/n): ")
        if go_again == "y":
            guessing_game()
        elif go_again == "n":
            print("Game Done")
            start = False
    elif user_guess > random_number:
        print("Too high!")
    elif user_guess < random_number:
        print("Too low!")
    elif user_guess <= 0:
        print("Invalid input!")
# TODO: Step into easy(10 guesses) or hard mode(5 guesses)
def guessing_game():
    """Play a guessing game"""
    start = True
    while start == True:
        # TODO: Print the welcome message
        print(logo)
        print("Welcome to the Guessing Game!")
        # TODO: Computer makes a guess of a random number between 1 and 100
        random_number = random.randint(1, 101)
        print("I'm thinking of a number between 1 and 100.")
        # TODO: Allow the user to make a choice on the difficulty either easy or hard
        user_difficulty = input("Choose a difficulty level: easy or hard: ")
        guesses_left = 0
        if user_difficulty == "easy":
            guesses_left = 10
        elif user_difficulty == "hard":
            guesses_left = 5

        for i in range(guesses_left):
            print(f"You have {guesses_left - i} Attempts left")
            user_guess = make_guess()
            if guesses_left - i == 1:
                guess_cheker(user_guess, random_number)
                print("You ran out of guesses!")
                print(f"The number was {random_number}")
                go_again = input("Do you want to play again? (y/n): ")
                if go_again == "y":
                    guessing_game()
                elif go_again == "n":
                    print("Game Done")
                    start = False
            else:
                guess_cheker(user_guess, random_number)
# TODO: Create a check for when your guesses have run out if the user
guessing_game()