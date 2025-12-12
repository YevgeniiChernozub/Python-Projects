# Local URL shortener using a JSON file as storage

import json
import random
import string
from pathlib import Path

FILE = Path("urls.json")

def load_urls():
    if FILE.exists():
        return json.loads(FILE.read_text(encoding="utf-8"))
    return {}

def save_urls(data):
    FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def make_code(length=6):
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))

def create_short(urls):
    code = make_code()
    while code in urls:
        code = make_code()
    urls[code] = url_input
    save_urls(urls)
    print("Short code:", code)

def get_url(urls):
    code = input("Enter code: ").strip()
    print(urls.get(code, "Not found"))

if __name__ == "__main__":
    urls = load_urls()
    while True:
        print("\n1) Create  2) Lookup  3) Exit")
        cmd = input("> ").strip()
        if cmd == "1":
            url_input = input("Long URL: ").strip()
            if url_input:
                create_short(urls)
            else:
                print("Empty URL.")
        elif cmd == "2":
            get_url(urls)
        elif cmd == "3":
            break
        else:
            print("Invalid.")