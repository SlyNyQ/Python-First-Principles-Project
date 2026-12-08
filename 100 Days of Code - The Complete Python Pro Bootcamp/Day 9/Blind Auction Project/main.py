# print("Hello")
# print("\n" * 100)
# input("Type something")
from art import *
print(logo)
# TODO-1: Ask the user for input
more_bidders = "yes"
bids = {}
while more_bidders == "yes":
    name = input("What is your name? ")
    price = int(input("What is your bid? £"))
    # TODO-2: Save data into dictionary {name: price}
    bids[name] = price
    keep_going = input("Are there any remaining bidders? ")
    print("\n" * 100)
    if keep_going == "no":
        more_bidders = "no"
    # TODO-3: Whether if new bids need to be added

#print(bids)
def find_highest_bidder(bidrec):
    highest_bid = 0
    winner = ""
    for bidder in bidrec:
        bidder_price = bidrec[bidder]
        if bidrec[bidder] > highest_bid:
            highest_bid = bidder_price
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}")
    return highest_bid
max_bidder = find_highest_bidder(bids)
# TODO-4: Compare bids in dictionary


