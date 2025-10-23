"""
workflow of  Project:
1- Input from user(Rock, Paper, Scissor)
2- Computer choice (computer will choose randomly not conditionally)
Result print

cases:
A- Rock= tie
Rock-Rock = tie
Rock - Paper = Paper win
Rock - Scissor= Rock wine

B-Paper
paper- Paper= tie
paper-Rock = Paper win
Paper- Scissor = Scissor win

c- Scissor
Scissor- Scissor = tie
scissor - Rock = Rock win
scissor-Paper= Scissor win
"""

import random
item_list =["Rock", "Paper", "Scissor"]

user_choice = input("Enter your move = Rock, Paper, Scissor:")
comp_choice= random.choice(item_list)

print("user choice is:", user_choice, "and computer choice is:", comp_choice)

if user_choice == comp_choice:
    print("Match is tie")

elif user_choice == "Rock":
    if comp_choice == "Paper":
        print("Paper covers Rock, computer win")
    else:
        print("Rock smashes Scissor, you win")

elif user_choice == "Paper":
    if comp_choice == "Scissor":
        print("Scissor cuts Paper, computer win")
    else:
        print("Paper covers Rock, you win")

elif user_choice == "Scissor":
    if comp_choice == "Rock":
        print("Rock smashes Scissor, computer win")
    else:
        print("Scissor cuts Paper, you win")