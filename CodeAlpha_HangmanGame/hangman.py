import random

# List of words
words = [
    "apple",
    "tiger",
    "banana",
    "school",
    "python"
]

# Select random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Wrong attempts
wrong_guesses = 0

# Maximum attempts
max_attempts = 6

print("===== HANGMAN GAME =====")

while wrong_guesses < max_attempts:

    display = ""

    # Show hidden word
    for letter in secret_word:

        if letter in guessed_letters:
            display += letter + " "

        else:
            display += "_ "

    print("\nWord:", display)

    # Win condition
    if "_" not in display:

        print("Congratulations! You Won")
        break

    guess = input("Enter one letter: ").lower()

    if guess in secret_word:

        if guess not in guessed_letters:

            guessed_letters.append(guess)

            print("Correct Guess")

        else:

            print("Already Entered")

    else:

        wrong_guesses += 1

        print("Wrong Guess")

    print(
        "Remaining Attempts:",
        max_attempts - wrong_guesses
    )

# Lose condition
if wrong_guesses == max_attempts:

    print("\nGame Over")

    print(
        "Correct Word:",
        secret_word
    )