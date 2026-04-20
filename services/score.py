# Scoreboard for the session
scoreboard = {
    "Player"   : 0,
    "Computer" : 0,
    "Draw"     : 0
}

# ✅ Function — updates score after each round
def update_score(winner):
    if winner in scoreboard:
        scoreboard[winner] += 1

# ✅ Function — displays the full scoreboard
def show_score():
    total = sum(scoreboard.values())
    print("\n======= SCOREBOARD =======")
    print(f"  🧑 You        : {scoreboard['Player']}")
    print(f"  💻 Computer   : {scoreboard['Computer']}")
    print(f"  🤝 Draws      : {scoreboard['Draw']}")
    print(f"  🎮 Total Rounds: {total}")
    print("===========================")
