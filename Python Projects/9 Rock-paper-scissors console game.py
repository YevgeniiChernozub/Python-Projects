# Rock-paper-scissors console game.

import random

CHOICES = {"r": "rock", "p": "paper", "s": "scissors"}

def decide(player, bot):
    if player == bot:
        return "draw"
    wins = {"r": "s", "p": "r", "s": "p"}
    return "player" if wins[player] == bot else "bot"

def main():
    while True:
        pick = input("Choose r (rock), p (paper), s (scissors) or q to quit: ").strip().lower()
        if pick == "q":
            break
        if pick not in CHOICES:
            print("Invalid.")
            continue
        bot = random.choice(list(CHOICES.keys()))
        result = decide(pick, bot)
        print(f"You: {CHOICES[pick]}  Bot: {CHOICES[bot]}")
        if result == "draw":
            print("Draw.")
        elif result == "player":
            print("You win!")
        else:
            print("Bot wins.")

if __name__ == "__main__":
    main()