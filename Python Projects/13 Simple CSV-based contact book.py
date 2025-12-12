# Simple CSV-based contact book.

import csv
from pathlib import Path

FILE = Path("contacts.csv")

def add_contact(name, phone):
    with FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([name, phone])
    print("Saved.")

def list_contacts():
    if not FILE.exists():
        print("No contacts.")
        return
    with FILE.open("r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            print("Name:", row[0], "| Phone:", row[1])

def main():
    while True:
        print("\n1) Add  2) List  3) Exit")
        cmd = input("> ").strip()
        if cmd == "1":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            if name and phone:
                add_contact(name, phone)
            else:
                print("Both fields required.")
        elif cmd == "2":
            list_contacts()
        elif cmd == "3":
            break
        else:
            print("Unknown command.")

if __name__ == "__main__":
    main()