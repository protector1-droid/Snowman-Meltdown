import random
from ascii_art import STAGES

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]


def get_random_word():
    """Selects a random word from the list."""
    return random.choice(WORDS)


def display_game_state(mistakes, max_mistakes, secret_word, guessed_letters, wrong_guesses):
    """Displays a formatted view of the snowman stage, word progress, and stats."""
    print("\n" + "=" * 40)
    print(f"Mistakes: {mistakes}/{max_mistakes}")
    print(STAGES[mistakes])

    display_word = " ".join(
        letter if letter in guessed_letters else "_" for letter in secret_word
    )
    print(f"Word:          {display_word}")

    if wrong_guesses:
        print(f"Wrong letters: {', '.join(sorted(wrong_guesses))}")
    print("=" * 40 + "\n")


def get_valid_guess(guessed_letters, wrong_guesses):
    """Prompts the user until a single, new alphabetical letter is entered."""
    while True:
        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Please enter a single alphabetical letter (a-z).")
        elif guess in guessed_letters or guess in wrong_guesses:
            print(f"You already tried '{guess}'. Please choose a different letter.")
        else:
            return guess


def play_game():
    """Runs a single round of Snowman Meltdown."""
    secret_word = get_random_word()
    guessed_letters = []
    wrong_guesses = []
    mistakes = 0
    max_mistakes = len(STAGES) - 1

    print("\n*** WELCOME TO SNOWMAN MELTDOWN! ***")

    while mistakes < max_mistakes:
        display_game_state(mistakes, max_mistakes, secret_word, guessed_letters, wrong_guesses)

        # Check win condition
        if all(letter in guessed_letters for letter in secret_word):
            print(f"🎉 Congratulations! You saved the snowman! The word was '{secret_word}'.")
            return

        guess = get_valid_guess(guessed_letters, wrong_guesses)

        if guess in secret_word:
            guessed_letters.append(guess)
            print(f"✔ Good job! '{guess}' is in the word.")
        else:
            wrong_guesses.append(guess)
            mistakes += 1
            print(f"✘ Sorry, '{guess}' is not in the word.")

    # Loss condition
    display_game_state(mistakes, max_mistakes, secret_word, guessed_letters, wrong_guesses)
    print(f"💧 Game Over! The snowman melted. The secret word was: '{secret_word}'")


def start_game_loop():
    """Handles replaying the game after a round finishes."""
    while True:
        play_game()
        while True:
            again = input("\nDo you want to play again? (y/n): ").strip().lower()
            if again in ("y", "yes", "j", "ja"):
                break
            elif again in ("n", "no", "nein"):
                print("Thanks for playing Snowman Meltdown! Goodbye!")
                return
            else:
                print("Please enter 'y' for yes or 'n' for no.")


if __name__ == "__main__":
    start_game_loop()
