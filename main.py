from services.game import play_round
from services.score import update_score, show_score


print("=====================================")
print("    STONE PAPER SCISSORS GAME   ")
print("=====================================")

while True:
    print("\n========== MENU ==========")
    print("1. Play a Round")
    print("2. View Scoreboard")
    print("3. Exit")
    print("===========================")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        winner = play_round()   
        if winner:
            update_score(winner)   
    elif choice == "2":
        show_score()

    elif choice == "3":
        show_score()
        print("\nThanks for playing! Goodbye ")
        break

    else:
        print(" Invalid choice! Enter 1, 2, or 3.")
