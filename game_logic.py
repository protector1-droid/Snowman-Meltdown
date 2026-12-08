import random
from ascii_art import STAGES

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]


def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]


def display_game_state(mistakes, secret_word, guessed_letters):
    """Displays the snowman stage and the current state of the secret word."""
    print(STAGES[mistakes])

    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word: ", display_word)
    print("\n")


def play_game():
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0
    max_mistakes = len(STAGES) - 1  # Stage 3 means completely melted

    print("Welcome to Snowman Meltdown!")

    while mistakes < max_mistakes:
        display_game_state(mistakes, secret_word, guessed_letters)

        # Check if all letters in secret_word have been guessed
        if all(letter in guessed_letters for letter in secret_word):
            print("Congratulations! You saved the snowman!")
            return

        guess = input("Guess a letter: ").lower()

        # Optional check for already guessed letters
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter.")
            continue

        if guess in secret_word:
            guessed_letters.append(guess)
            print(f"Good job! '{guess}' is in the word.")
        else:
            mistakes += 1
            print(f"Sorry, '{guess}' is not in the word.")

    # Loop ends when mistakes == max_mistakes
    display_game_state(mistakes, secret_word, guessed_letters)
    print(f"Game Over! The snowman melted. The secret word was: '{secret_word}'")


if __name__ == "__main__":
    play_game()
