print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("\nWelcome to Treasure Island.")
print("Your mission is to find the treasure.\n")
print("You're at a cross road. where do you wanna go? ")
cross_road=input(" Type Left or Right : ")
if cross_road.lower() == "right":
    print("You've fell from a cliff. Game Over")
else :
    print("\nYou've come to the lake. There is an island in the middle of the lake.")
    lake=input('Type "wait" to wait for a boat. Type "swim" to swim across : ')
    if lake.lower() == "swim":
        print("You've been attacked by piranha's Game Over")
    else:
        print('\nYou reached the island !!')
        door=input("Which door do you choose? Red ,Blue ,Yellow : ")
        if door.lower() == "red":
            print("\nYou Found the Treasure !!")
            
        elif door.lower() == "blue":
            print("Its a Room of fire. Game over")
        elif door.lower() == "yellow":
            print("Its a Room of beasts. Game over")
        else :
            print("You choose a room that doesn't exist. Game over")