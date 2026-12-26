
import random

# Hangman ASCII Art
HANGMAN_STAGES = [
    """
     +---+
     |   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]


# Load words from text file
def load_words():
    try:
        with open("words.txt", "r", encoding="utf-8") as file:
            words = [
                line.strip().lower()
                for line in file
                if line.strip().isalpha()
            ]

        if words:
            return words

    except FileNotFoundError:
        print("words.txt not found. Using default words.")

    return [
        "python", "computer", "programming",
        "developer", "hangman", "keyboard",
        "software", "internet", "science"
    ]


# Display current game status
def display_game(word, guessed_letters, wrong_attempts):

    print(HANGMAN_STAGES[wrong_attempts])

    print("Secret Word: ", end="")

    for letter in word:
        if letter in guessed_letters:
            print(letter.upper(), end=" ")
        else:
            print("_", end=" ")

    print("\n")

    print("Guessed Letters:",
          " ".join(sorted(guessed_letters)) or "None")

    print("Attempts Remaining:", 6 - wrong_attempts)


# Main game function
def play_hangman():

    words = load_words()
    secret_word = random.choice(words)

    guessed_letters = set()
    wrong_attempts = 0
    max_attempts = 6

    print("\n================================")
    print("       WELCOME TO HANGMAN")
    print("================================")

    print("Guess the hidden word!")
    print("You have 6 incorrect attempts.\n")

    while wrong_attempts < max_attempts:

        display_game(secret_word, guessed_letters, wrong_attempts)

        guess = input("Enter a letter: ").strip().lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Enter only one letter.\n")
            continue

        # Check duplicate guesses
        if guess in guessed_letters:
            print("You already guessed this letter!\n")
            continue

        guessed_letters.add(guess)

        # Check the guessed letter
        if guess in secret_word:
            print("Correct Guess!\n")
        else:
            wrong_attempts += 1
            print("Wrong Guess!\n")

        # Check winning condition
        if all(letter in guessed_letters for letter in secret_word):

            print("\n================================")
            print("       CONGRATULATIONS!")
            print("================================")

            print("Correct Word:", secret_word.upper())
            print("You Won the Game!")

            return

    # Game over after 6 wrong attempts
    display_game(secret_word, guessed_letters, wrong_attempts)

    print("\n================================")
    print("           GAME OVER")
    print("================================")

    print("Correct Word:", secret_word.upper())
    print("You Lost the Game!")
    print("Better Luck Next Time!")

    return


# Start the game
if __name__ == "__main__":
    play_hangman()

print("\nThank you for playing Hangman!")
