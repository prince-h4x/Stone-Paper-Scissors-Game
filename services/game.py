import random   # ✅ random module used here

CHOICES = ["Stone", "Paper", "Scissors"]

# ✅ Function 1 — generates computer's random choice
def get_computer_choice():
    return random.choice(CHOICES)

# ✅ Function 2 — decides who wins the round
def get_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "Draw"

    wins_against = {
        "Stone"    : "Scissors",
        "Paper"    : "Stone",
        "Scissors" : "Paper"
    }

    if wins_against[player_choice] == computer_choice:
        return "Player"
    else:
        return "Computer"

# ✅ Function 3 — runs one full round and shows the result
def play_round():
    print("\nOptions: Stone | Paper | Scissors")
    player_choice = input("Your choice: ").strip().capitalize()

    if player_choice not in CHOICES:
        print("❌ Invalid choice! Please enter Stone, Paper, or Scissors.")
        return

    computer_choice = get_computer_choice()
    print(f"Computer chose: {computer_choice}")

    winner = get_winner(player_choice, computer_choice)

    # ✅ Show winner/result after each round
    if winner == "Draw":
        print("🤝 Result: It's a Draw!")
    elif winner == "Player":
        print("🎉 Result: You Win this round!")
    else:
        print("💻 Result: Computer Wins this round!")

    return winner
