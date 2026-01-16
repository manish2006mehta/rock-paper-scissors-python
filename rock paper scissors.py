"""
Project Name: Rock Paper Scissors Game

Description:
This program allows a user to play the Rock, Paper, Scissors game
against the computer. The computer randomly chooses an option, and
the winner is decided based on standard game rules.

Rules:
- Rock beats Scissors
- Scissors beats Paper
- Paper beats Rock
"""

import random 
item_list = ["Rock", "Paper", "Scissor"]

while True: 
    comp_choice = random.choice(item_list)
    user_choice = input("Enter your move (Rock, Paper, Scissor) or type 'stop' to exit: ")
    user_choice = user_choice.title()

    if user_choice == "Stop":
        print("The game is over. Thank you!")
        break
    else:
        print(f"Your choice is {user_choice} and Computer choice is {comp_choice}")
        if comp_choice == user_choice:
            print("Match tied! Try again.")
        elif comp_choice == "Rock" and user_choice == "Paper":
            print("You win! Paper beats Rock.")
        elif comp_choice == "Rock" and user_choice == "Scissor":
            print("You lose! Rock beats Scissor.")
        elif comp_choice == "Paper" and user_choice == "Rock":
            print("You lose! Paper beats Rock.")
        elif comp_choice == "Paper" and user_choice == "Scissor":
            print("You win! Scissor beats Paper.")
        elif comp_choice == "Scissor" and user_choice == "Rock":
            print("You win! Rock beats Scissor.")
        elif comp_choice == "Scissor" and user_choice == "Paper":
            print("You lose! Scissor beats Paper.")    
        else:
            print("Invalid input! Please choose Rock, Paper, or Scissor.")




        