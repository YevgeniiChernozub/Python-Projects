# Dice roller that supports NdM format like 3d6.

import random

def roll_once(sides):
    return random.randint(1, sides)

def roll_notation(notation):
    """Parse simple notation like '3d6' or 'd20' or '6'."""
    n = 1
    s = 6
    if "d" in notation:
        parts = notation.split("d")
        if parts[0]:
            n = int(parts[0])
        s = int(parts[1])
    else:
        s = int(notation)
    results = [roll_once(s) for _ in range(n)]
    return results

if __name__ == "__main__":
    notation = input("Enter dice (e.g. '3d6' or 'd20' or '6'): ").strip() or "1d6"
    try:
        res = roll_notation(notation)
        print("Rolls:", res, " Sum:", sum(res))
    except Exception as e:
        print("Invalid input.", e)