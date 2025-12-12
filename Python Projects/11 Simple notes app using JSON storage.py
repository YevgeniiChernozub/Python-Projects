# Simple notes app using JSON storage.

import json
from pathlib import Path

FILE = Path("notes.json")

def load():
    if FILE.exists():
        return json.loads(FILE.read_text(encoding="utf-8"))
    return []

def save(notes):
    FILE.write_text(json.dumps(notes, ensure_ascii=False, indent=2), encoding="utf-8")

def add(notes):
    n = input("Note text: ").strip()
    if n:
        notes.append(n)
        save(notes)
        print("Saved.")
    else:
        print("Empty not saved.")

def list_notes(notes):
    if not notes:
        print("No notes.")
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note}")

def delete(notes):
    list_notes(notes)
    try:
        idx = int(input("Delete number: ")) - 1
        if 0 <= idx < len(notes):
            notes.pop(idx)
            save(notes)
            print("Deleted.")
        else:
            print("Invalid number.")
    except ValueError:
        print("Invalid input.")

if __name__ == "__main__":
    notes = load()
    while True:
        print("\n1) Add  2) List  3) Delete  4) Exit")
        cmd = input("> ").strip()
        if cmd == "1":
            add(notes)
        elif cmd == "2":
            list_notes(notes)
        elif cmd == "3":
            delete(notes)
        elif cmd == "4":
            break
        else:
            print("Unknown command.")