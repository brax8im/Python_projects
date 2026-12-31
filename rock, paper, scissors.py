import random

options = ("rock", "paper", "scissors")


playing = True

while playing:
    decision = input("Do you wanna play? (Y / N): ").upper()
    if decision == "Y":
        player = None
        computer = random.choice(options)
        while player not in options:
            player = input("Enter a choice (rock, paper, scissors): ").lower()

        print(f"Player: {player}")
        print(f"Computer: {computer}")

        if player == computer:
            print("It's a tie!")
        elif player == "rock" and computer == "scissors":
            print("You win!")
        elif player == "paper" and computer == "rock":
            print("You win!")
        elif player == "scissors" and computer == "paper":
            print("You win!")
        else:
            print("You lose!")
    elif decision == "N":
        print("See you later!")
        playing = False
    else:
        print("Please enter Y or N.")



