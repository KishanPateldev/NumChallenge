import math
import random


def read_positive_int(prompt, minimum=1, maximum=None):
    """Keep asking until the user types a whole number within the allowed range."""
    while True:
        raw = input(prompt).strip()
        if not raw.isdigit():
            print("That's not a number, try again.")
            continue

        value = int(raw)
        if value < minimum:
            print(f"Please type a number of at least {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"Please type a number no bigger than {maximum}.")
        else:
            return value


def play_round(top_of_range):
    """Play one round. Returns the number of guesses used, or None if out of attempts."""
    secret = random.randint(1, top_of_range)
    max_guesses = max(1, math.ceil(math.log2(top_of_range))) + 1
    print(f"\nI'm thinking of a number between 1 and {top_of_range}.")
    print(f"You have {max_guesses} guesses. Good luck!")

    for guesses_used in range(1, max_guesses + 1):
        remaining = max_guesses - guesses_used + 1
        guess = read_positive_int(
            f"Make a guess ({remaining} left): ", minimum=1, maximum=top_of_range
        )

        if guess == secret:
            print(f"You got it in {guesses_used} guess{'es' if guesses_used > 1 else ''}!")
            return guesses_used
        elif guess > secret:
            print("Too high!")
        else:
            print("Too low!")

    print(f"Out of guesses! The number was {secret}.")
    return None


def main():
    print("=== Number Guessing Game ===")
    top_of_range = read_positive_int("Pick the top of the range (e.g. 100): ", minimum=2)

    best_score = None
    while True:
        score = play_round(top_of_range)
        if score is not None and (best_score is None or score < best_score):
            best_score = score
            print("New best score this session!")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            break

    if best_score is not None:
        print(f"Best score this session: {best_score} guesses. Thanks for playing!")
    else:
        print("Thanks for playing!")


if __name__ == "__main__":
    main()
