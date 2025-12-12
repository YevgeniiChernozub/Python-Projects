# Mini banking simulator to demonstrate simple state management.

import json
from pathlib import Path

FILE = Path("accounts.json")

def load():
    if FILE.exists():
        return json.loads(FILE.read_text(encoding="utf-8"))
    return {}

def save(data):
    FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def create_account(data, name):
    if name in data:
        print("Account exists.")
    else:
        data[name] = 0.0
        save(data)
        print("Account created.")

def deposit(data, name, amount):
    if name in data:
        data[name] += amount
        save(data)
        print("Deposited.")
    else:
        print("No such account.")

def withdraw(data, name, amount):
    if name not in data:
        print("No such account.")
        return
    if data[name] >= amount:
        data[name] -= amount
        save(data)
        print("Withdrawn.")
    else:
        print("Insufficient funds.")

def main():
    data = load()
    owner = "me"
    if owner not in data:
        create_account(data, owner)
    while True:
        print("\n1) Balance  2) Deposit  3) Withdraw  4) Exit")
        cmd = input("> ").strip()
        if cmd == "1":
            print("Balance:", data.get(owner, 0.0))
        elif cmd == "2":
            try:
                amt = float(input("Amount: "))
                deposit(data, owner, amt)
            except ValueError:
                print("Invalid number.")
        elif cmd == "3":
            try:
                amt = float(input("Amount: "))
                withdraw(data, owner, amt)
            except ValueError:
                print("Invalid number.")
        elif cmd == "4":
            break
        else:
            print("Unknown command.")

if __name__ == "__main__":
    main()