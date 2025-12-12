# small terminal flashcards app using JSON for storage2

import json
from pathlib import Path

FILE = Path("cards.json")

def load_cards():
    """Load cards as dict term->definition."""
    if not FILE.exists():
        return {}
    return json.loads(FILE.read_text(encoding="utf-8"))

def save_cards(cards):
    """Save cards to JSON file."""
    FILE.write_text(json.dumps(cards, ensure_ascii=False, indent=2), encoding="utf-8")

def add_card(cards):
    term = input("Term: ").strip()
    if not term:
        print("Empty term skipped.")
        return
    definition = input("Definition: ").strip()
    cards[term] = definition
    save_cards(cards)
    print("Card saved.")

def study(cards):
    """Simple study mode: show term, wait for Enter, show definition."""
    for term, definition in cards.items():
        input(f"Term: {term}  (press Enter to see definition)")
        print("Definition:", definition)
        print("-" * 20)

def main():
    cards = load_cards()
    while True:
        print("\n1) Add  2) Study  3) List  4) Exit")
        choice = input("> ").strip()
        if choice == "1":
            add_card(cards)
        elif choice == "2":
            if cards:
                study(cards)
            else:
                print("No cards yet.")
        elif choice == "3":
            for t in cards:
                print("-", t)
        elif choice == "4":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()