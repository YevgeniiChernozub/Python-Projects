# Small todo list stored in JSON

import json
from pathlib import Path

FILE = Path("todo.json")

def load():
    if FILE.exists():
        return json.loads(FILE.read_text(encoding="utf-8"))
    return []

def save(items):
    FILE.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")

def add_task(items):
    task = input("Task description: ").strip()
    if task:
        items.append({"task": task, "done": False})
        save(items)
        print("Added.")
    else:
        print("Empty task not added.")

def list_tasks(items):
    if not items:
        print("No tasks.")
        return
    for i, it in enumerate(items, 1):
        status = "✓" if it["done"] else " "
        print(f"{i}. [{status}] {it['task']}")

def mark_done(items):
    list_tasks(items)
    try:
        idx = int(input("Which number to mark done? ")) - 1
        if 0 <= idx < len(items):
            items[idx]["done"] = True
            save(items)
            print("Marked done.")
        else:
            print("Invalid number.")
    except ValueError:
        print("Invalid input.")

def main():
    items = load()
    while True:
        print("\n1) Add  2) List  3) Done  4) Exit")
        cmd = input("> ").strip()
        if cmd == "1":
            add_task(items)
        elif cmd == "2":
            list_tasks(items)
        elif cmd == "3":
            mark_done(items)
        elif cmd == "4":
            break
        else:
            print("Unknown command.")

if __name__ == "__main__":
    main()