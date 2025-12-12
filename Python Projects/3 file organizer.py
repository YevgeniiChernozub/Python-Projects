# Organize files in a folder into subfolders by extension.

import os
import shutil
from pathlib import Path

def organize(path):
    p = Path(path)
    if not p.exists() or not p.is_dir():
        print("Path not found or not a directory.")
        return
    for item in p.iterdir():
        if item.is_file():
            ext = item.suffix.lower() or ".noext"
            folder = p / ext.replace(".", "")
            folder.mkdir(exist_ok=True)
            # Move file into folder
            shutil.move(str(item), str(folder / item.name))
    print("Organizing done.")

if __name__ == "__main__":
    path = input("Directory to organize (default .): ").strip() or "."
    organize(path)
