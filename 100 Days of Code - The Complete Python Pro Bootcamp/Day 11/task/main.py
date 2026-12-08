# TODO: Import random module
import random
from art import *

# TODO: Create a Dictionary for the cards

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 10]

# TODO: Create variables for the initial deal of cards

#Create a function or loop for starting the Game

# TODO: Create a function to deal a random card from the deck
def deal(cards):
    """Picks Random cards and deals them."""
    rand_card = random.choice(cards)
    return rand_card

# TODO: Create a function to calculate the score of a hand
def hand_score(hand):
    """Calculates the hand score."""
    score = sum(hand)
    # TODO: Handle Ace value adjustment (11 -> 1 if score exceeds 21)
    if score > 21 and 11 in hand:
        hand.remove(11)
        hand.append(1)
        score = sum(hand)
    return score

def bust_check(hand_score):
    if hand_score > 21:
        print("Bust")
    elif hand_score < 21:
        return hand_score


def blackjack():
    start = True
    while start == True:
        #dealers_hand.clear()
        #gamblers_hand.clear()
        dealers_hand = []
        gamblers_hand = []

        # TODO: Deal two cards to the player

        # TODO: Deal two cards to the computer (dealer)
        for i in range(2):
            dealers_hand.append(deal(cards))
            gamblers_hand.append(deal(cards))

        dealers_score = hand_score(dealers_hand)
        gamblers_score = hand_score(gamblers_hand)

        # TODO: Display the player's cards and current score
        print(f"Your hand: {gamblers_hand}\nYour current score: {gamblers_score}")

        # TODO: Display one of the dealer's cards
        print(f"Dealer Card: {dealers_hand[0]}")

        # TODO: Ask the player if they want another card
        hit = input("Would you like another card? (yes/no): ")
        stand = False
        # TODO: Continue drawing cards until player stands or busts
        while stand == False:
            # TODO: If player chooses yes, deal another card
            if hit == "yes":
                gamblers_hand.append(deal(cards))
                gamblers_score = hand_score(gamblers_hand)
                print(f"Your new hand: {gamblers_hand}\nYour current score: {gamblers_score}")

                if gamblers_score > 21:
                    print("Bust")
                    stand = True
                else:
                    hit = input("Would you like another card? (yes/no): ")

            elif hit == "no":
                print("You stand")
                stand = True

            else:
                print("You entered an invalid input")
                hit = input("Please re-enter. Would you like another card? (yes/no): ")
        # TODO: Dealer draws cards until score reaches at least 17
        while dealers_score < 17 and dealers_score < 21:
            dealers_hand.append(deal(cards))
            dealers_score = hand_score(dealers_hand)

        dealers_score = hand_score(dealers_hand)
        gamblers_score = hand_score(gamblers_hand)

        # TODO: Handle Blackjack (21 with first two cards)
        if dealers_score == 21 or gamblers_score == 21:
            print("Blackjack!")
            if dealers_score == 21:
                print("Dealer wins!")
            else:
                print("Gambler wins!")
        # TODO: Compare player and dealer scores
        # TODO: Determine win, lose, or draw outcome
        elif dealers_score > gamblers_score and dealers_score <= 21:
            print("Dealer wins!")
        elif dealers_score > gamblers_score and dealers_score > 21:
            print("Gambler wins!")
        elif gamblers_score > dealers_score and gamblers_score > 21:
            print("Dealer wins!")
        elif gamblers_score > dealers_score and gamblers_score <= 21:
            print("Gambler wins!")
        elif dealers_score == gamblers_score:
            print("Draw")

        # TODO: Display final hands and scores
        print(f"Your final score: {gamblers_score} and final hand: {gamblers_hand}")
        print(f"Dealer's final score: {dealers_score} and final hand: {dealers_hand}")
        # TODO: Ask if the player wants to play again
        cont = input("Would you like to play again? (yes/no): ")
        # TODO: Restart the game if the player chooses yes
        if cont == "yes":
            blackjack()
        elif cont == "no":
            start = False
            "See you later"


print(logo)
print("Welcome to the Blackjack!")
play = input("Would you like to play a game? (yes/no): ")
if play == "yes":
    blackjack()
elif play == "no":
    print("No worries, goodbye!")
    # print("Dealer's Hand: ", dealers_hand)
    # print("Gambler's Hand: ", gamblers_hand)
    # print(dealers_score)
    # print(gamblers_score)











