"""Number Guessing Game - a simple terminal game."""
import random


def play():
    low, high, max_tries = 1, 100, 7
    secret = random.randint(low, high)
    print(f"I'm thinking of a number between {low} and {high}.")
    print(f"You have {max_tries} tries.\n")

    for attempt in range(1, max_tries + 1):
        while True:
            raw = input(f"Guess #{attempt}: ").strip()
            try:
                guess = int(raw)
                break
            except ValueError:
                print("Please enter a whole number.")

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"🎉 Correct! You got it in {attempt} tries.")
            return

    print(f"Out of tries! The number was {secret}.")


def main():
    print("=== Number Guessing Game ===")
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
        print()


if __name__ == "__main__":
    main()
