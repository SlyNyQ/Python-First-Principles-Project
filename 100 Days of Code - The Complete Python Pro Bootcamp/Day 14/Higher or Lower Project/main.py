# TODO: Import random module and game data
import random

import game_data
from art import *
from game_data import *

# TODO: Use random module to select a random person from the game data dictionary
def random_idol(dictionary):
    """Selects a random idol from the dictionary"""
    rand_idol = random.choice(dictionary)
    return rand_idol
# TODO: Create a game conditional variable called wrong = False
wrong = False
score = 0
rep = 0
winner = {}
selected = {}
unselected = {}

# TODO: Set up a while loop either inside a function or in the top level that runs until
#  wrong == True
while wrong == False:
    print(logo)
    # TODO: Create an empty variable called winner to store the winner from the game data
    #  dictionary

    # TODO: If winner is empty call 2 random people from the game condition variable print
    #  vs from art in between them
    if winner == {}:
        person1 = random_idol(game_data.data)
        person2 = random_idol(game_data.data)
        if person1 == person2:
            person2 = random_idol(game_data.data)
        else:
            print(f"Compare A: {person1['name']}, a {person1['description']}, from {person1['country']}")
            print(vs)
            print(f"Against: {person2['name']}, a {person2['description']}, from {person2['country']}")
    else:
        person1 = winner
        person2 = random_idol(game_data.data)
        print(f"Compare A: {person1['name']}, a {person1['description']}, from {person1['country']}")
        print(vs)
        print(f"Against: {person2['name']}, a {person2['description']}, from {person2['country']}")

    # TODO: Create an input variable that allows the user to select A or B
    choice = input("Who has more followers? Type 'A' or 'B': ").lower()

    # TODO: Create a function that takes in choice and the two people from the dictionary
    #  and returns the chosen person
    if choice == 'a':
        selected = person1
        unselected = person2
        #print(selected)

    elif choice == 'b':
        selected = person2
        unselected = person1
        #print(selected)

    # TODO: Create an if,elif, else condition that compares the followers key from the random dicts
    if selected['follower_count'] > unselected['follower_count']:
        print("Well done that is right")
        winner = selected
        score += 1
        rep +=1
    elif unselected['follower_count'] > selected['follower_count']:
        print(f"Wrong Bad choice, Your final score is {score}")
        winner = {}
        wrong = True

    if rep > 3:
        winner = {}
        rep = 0
    # TODO: If the followers for your selection is higher than the other store that variable
    #  as winner If lower wrong = True and the game ends