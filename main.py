from art import logo
print(logo)
# TODO-1: Ask the user for input
bid = {}
while True:
    name = input("What is your Name? ")
    price = int(input("What is your Bid?$"))
    others = input("Are there any other bidders? Type 'yes or 'no'.").lower()

    bid [name]= price

    if others == "yes":
        print("\n" * 20)
    else:
        break
def highest_bidder(bidding):
    highest_bid=0
    bidder_name= ""
    for bidder in bidding:
        bid_amount = bidding[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            bidder_name=bidder
    print(f"The highest bidder is {bidder_name} with ${highest_bid}")

highest_bidder(bid)




# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary


