"""Core game logic and user interaction for Snowman Meltdown."""

import random
from ascii_art import STAGES

WORDS = ["python", "git", "github", "snowman", "meltdown"]


def get_random_word() -> str:
    """Select and return a random word from the predefined list."""
    return random.choice(WORDS)


def is_word_guessed(secret_word: str, guessed_letters: set[str]) -> bool:
    """Return True if all letters in secret_word have been guessed."""
    return all(letter in guessed_letters for letter in secret_word)


def display_game_state(
    mistakes: int,
    max_mistakes: int,
    secret_word: str,
    guessed_letters: set[str],
    wrong_guesses: set[str],
) -> None:
    """Print the current snowman stage, word progress, and wrong guesses."""
    print("\n" + "=" * 40)
    print(f"Mistakes: {mistakes}/{max_mistakes}")
    print(STAGES[mistakes])

    display_word = " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )
    print(f"Word:          {display_word}")

    if wrong_guesses:
        formatted_wrong = ", ".join(sorted(wrong_guesses))
        print(f"Wrong letters: {formatted_wrong}")
    print("=" * 40 + "\n")


def get_valid_guess(
    guessed_letters: set[str], wrong_guesses: set[str]
) -> str:
    """Prompt the user until a single, new alphabetical letter is entered."""
    while True:
        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Please enter a single letter (a-z).")
        elif guess in guessed_letters or guess in wrong_guesses:
            print(f"You already tried '{guess}'. Choose a different letter.")
        else:
            return guess


def ask_play_again() -> bool:
    """Ask the user if they want to play another round."""
    while True:
        answer = input("\nDo you want to play again? (y/n): ").strip().lower()
        if answer in ("y", "yes", "j", "ja"):
            return True
        if answer in ("n", "no", "nein"):
            return False
        print("Invalid input! Please enter 'y' for yes or 'n' for no.")


def play_round() -> None:
    """Execute a single round of Snowman Meltdown."""
    secret_word = get_random_word()
    guessed_letters: set[str] = set()
    wrong_guesses: set[str] = set()
    mistakes = 0
    max_mistakes = len(STAGES) - 1

    print("\n*** WELCOME TO SNOWMAN MELTDOWN! ***")

    while mistakes < max_mistakes:
        display_game_state(
            mistakes, max_mistakes, secret_word, guessed_letters, wrong_guesses
        )

        if is_word_guessed(secret_word, guessed_letters):
            print(
                f"Congratulations! You saved the snowman! "
                f"The word was '{secret_word}'."
            )
            return

        guess = get_valid_guess(guessed_letters, wrong_guesses)

        if guess in secret_word:
            guessed_letters.add(guess)
            print(f"Good job! '{guess}' is in the word.")
        else:
            wrong_guesses.add(guess)
            mistakes += 1
            print(f"Sorry, '{guess}' is not in the word.")

    display_game_state(
        mistakes, max_mistakes, secret_word, guessed_letters, wrong_guesses
    )
    print(
        f"Game Over! The snowman melted. "
        f"The secret word was: '{secret_word}'"
    )


def start_game() -> None:
    """Run the main game loop with replay support."""
    while True:
        play_round()
        if not ask_play_again():
            print("Thanks for playing Snowman Meltdown! Goodbye!")
            break


if __name__ == "__main__":
    start_game()
