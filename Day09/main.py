
from art import logo

answer = True
bid_dict = {}
print("\n"*20)
print(logo)
while answer != False:
    name = input("What is your name? ")
    bid = int(input("What is your bid? $"))
    bid_dict[name] = bid

    more_bid= input("If Anyone wants to add a Bid Type 'yes' , Otherwise type 'no' : ").lower()
    if more_bid == 'yes' :
        print("\n"*50)
        print(logo)
    else :
        value_list = []
        for key in bid_dict :
            value_list.append(bid_dict[key])
        highest_value = max(value_list)

        for  key in bid_dict :
            if bid_dict[key] == highest_value:
                print(f"\n\nThe Highest Bidder is {key} with a bid of ${highest_value}\n\n")
            else :
                continue

        answer = False

