rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
import random
print("Type 0 for Rock , 1 for Paper , 2 for Scissors")
list1=[rock,paper,scissors]
user_choice = int(input("Enter your choice: "))
if user_choice > 2 or user_choice < 0 :
    print("Invalid Choice")
else:
    print("The User choose: ")
    print(list1[user_choice])

computer_choice = random.randint(0,2)
print("The computer choose")
print(list1[computer_choice])

if user_choice == 0 :
    if computer_choice == 1:
        print("The computer Wins\n")
    elif computer_choice == 2:
        print("The User Wins\n")
    else:
        print("Its an Draw\n")
elif user_choice == 1 :
    if computer_choice == 0:
        print("The user Wins\n")
    elif computer_choice == 2:
        print("The computer Wins\n")
    else:
        print("Its an Draw\n")
elif user_choice == 2 :
    if computer_choice == 0:
        print("The computer Wins\n")
    elif computer_choice == 1:
        print("The User Wins\n")
    else:
        print("Its an Draw\n")
else:
    print("Try Again by Entering 0,1,2")
