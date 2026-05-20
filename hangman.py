import random

# List of words
words = ["python", "apple", "laptop", "camera", "school"]

# Random word choose karna
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_guesses = 6

print("Welcome to Hangman Game!")

while wrong_guesses < max_guesses:

    display_word = ""

    # Word display karna
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Win condition
    if "_" not in display_word:
        print("Congratulations! You guessed the word.")
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Check input
    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    # Correct ya wrong check
    if guess in word:
        print("Correct Guess!")
    else:
        wrong_guesses += 1
        print("Wrong Guess!")
        print("Remaining guesses:", max_guesses - wrong_guesses)

# Lose condition
if wrong_guesses == max_guesses:
    print("\nYou Lost!")
    print("The word was:", word)