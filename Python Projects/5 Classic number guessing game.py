# Classic number guessing game.

import random

def play():
    number = random.randint(1, 100)
    attempts = 0
    print("I'm thinking of a number between 1 and 100.")
    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a number.")
            continue
        attempts += 1
        if guess == number:
            print(f"Correct! Attempts: {attempts}")
            break
        elif guess < number:
            print("Higher.")
        else:
            print("Lower.")

if __name__ == "__main__":
    play()