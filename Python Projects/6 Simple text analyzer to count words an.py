# Simple text analyzer to count words and show top words.

import re
from collections import Counter

def analyze(text):
    # Extract words (basic)
    words = re.findall(r"\w+", text.lower())
    c = Counter(words)
    print("Total words:", len(words))
    print("Unique words:", len(c))
    print("Top 10 words:", c.most_common(10))

if __name__ == "__main__":
    print("Paste text (end with an empty line):")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    text = "\n".join(lines)
    if text.strip():
        analyze(text)
    else:
        print("No text provided.")