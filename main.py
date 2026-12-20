from art import bidin_competition
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

print(bidin_competition)

bids = {}

def biding():
    bidder_name = input("What is your name?: ").lower()
    bidder_bid = int(input("What is your bid?:  $ "))
    bids[bidder_name] = bidder_bid

biding()

other_bidders = input("Are there any other bidders? ").lower()
while other_bidders not in ("yes","no"):
    other_bidders = input("thats not a valid input: ").lower()

all_bids = []
all_biders = []
while other_bidders == "yes":
    clear()
    biding()
    other_bidders = input("Are there any other bidders? ").lower()
    while other_bidders not in ("yes","no"):
        other_bidders = input("thats not a valid input: ").lower()
else:
    for winner in bids:
        all_biders.append(winner)
        all_bids.append(bids[winner])

highest_bid = 0
winner = ""

for n in range(len(all_bids)):
    if all_bids[n]>highest_bid:
        highest_bid=all_bids[n]
        winner= all_biders[n]

print(f"The winner is {winner} with ${highest_bid}")
