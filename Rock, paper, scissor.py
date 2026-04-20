import random

item_list = ["Rock", "Paper", "Scissors"]

# Get user input and standardize it
user_choice = input("Enter your move (Rock, Paper, Scissors): ").capitalize()

# Validate input
if user_choice not in item_list:
    print("Invalid choice! Please choose Rock, Paper, or Scissors.")
else:
    computer_choice = random.choice(item_list)

    print(f"User choice = {user_choice}, Computer choice = {computer_choice}")

    if user_choice == computer_choice:
        print("Match Tie 🤝")

    elif user_choice == "Rock":
        if computer_choice == "Paper":
            print("Paper covers Rock → Computer wins ❌")
        else:
            print("Rock smashes Scissors → You win ✅")

    elif user_choice == "Paper":
        if computer_choice == "Scissors":
            print("Scissors cuts Paper → Computer wins ❌")
        else:
            print("Paper covers Rock → You win ✅")

    elif user_choice == "Scissors":
        if computer_choice == "Rock":
            print("Rock smashes Scissors → Computer wins ❌")
        else:
            print("Scissors cuts Paper → You win ✅")