"""
Number Guessing Game
--------------------
Simple console-based number guessing game.

Rules:
- Computer chooses a random number between 1 and 100.
- Player has limited attempts to guess the number.
- After each guess, player is told if the guess is too high or too low.
"""

import random

def play_game():
    print("====================================")
    print("      Welcome to Guess the Number   ")
    print("====================================")
    print("I have selected a number between 1 and 100.")
    print("Can you guess it in 7 attempts?")
    print()

    # computer chooses a number
    secret_number = random.randint(1, 100)
    attempts_left = 7

    while attempts_left > 0:
        print(f"Attempts left: {attempts_left}")
        guess_input = input("Enter your guess (1–100): ")

        # basic validation
        if not guess_input.isdigit():
            print("Please enter only numbers!")
            print("-" * 40)
            continue

        guess = int(guess_input)

        if guess < 1 or guess > 100:
            print("Your guess must be between 1 and 100.")
            print("-" * 40)
            continue

        if guess == secret_number:
            print(f"🎉 Correct! You guessed the number {secret_number}.")
            print("Well played!")
            break
        elif guess < secret_number:
            print("Too low! Try a bigger number.")
        else:
            print("Too high! Try a smaller number.")

        attempts_left -= 1
        print("-" * 40)

    if attempts_left == 0:
        print("Out of attempts! Better luck next time.")
        print(f"The correct number was: {secret_number}")

if __name__ == "__main__":
    play_game()
