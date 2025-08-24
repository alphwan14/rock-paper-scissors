import random

def get_choice():
    options = ["rock", "paper", "scissor"]
    player_choice = input("Enter a value (rock, paper, scissor): ").lower()
    while player_choice not in options:
        print("Invalid choice. Try again!")
        player_choice = input("Enter rock, paper, or scissor: ").lower()
    computer_choice = random.choice(options)
    return {"player": player_choice, "computer": computer_choice}

def determine_winner(player, computer):
    if player == computer:
        return "It's a tie!"
    elif (player == "rock" and computer == "scissor") \
         or (player == "paper" and computer == "rock") \
         or (player == "scissor" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

def play_game():
    print("=== Rock Paper Scissors ===")
    choices = get_choice()
    player = choices["player"]
    computer = choices["computer"]
    print(f"\nYou chose: {player}")
    print(f"Computer chose: {computer}")
    result = determine_winner(player, computer)
    print(result)

if __name__ == "__main__":
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").lower()
        if again != "y":
            print("Thanks for playing!")
            break
