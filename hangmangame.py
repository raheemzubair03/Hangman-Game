import random

def hangman():
    # List of possible words
    words = ["python", "programming", "hangman", "developer", "condition", "loop"]
    
    # Randomly choose a word
    word_to_guess = random.choice(words)
    guessed_letters = set()
    attempts_left = 6  # Number of wrong guesses allowed

    print("=== Welcome to Hangman ===")
    print("Guess the word, one letter at a time.")

    # Main game loop
    while attempts_left > 0:
        # Display current progress
        display_word = "".join([letter if letter in guessed_letters else "_" for letter in word_to_guess])
        print("\nWord:", display_word)
        print(f"Attempts left: {attempts_left}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")

        # Check win condition
        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word:", word_to_guess)
            break

        # Get user input
        guess = input("Enter a letter: ").lower().strip()

        # Input validation
        if not guess.isalpha() or len(guess) != 1:
            print("❌ Invalid input. Please enter a single alphabet letter.")
            continue

        # Check if letter already guessed
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        # Add guess to guessed letters
        guessed_letters.add(guess)

        # Conditional check: correct or wrong guess
        if guess in word_to_guess:
            print("✅ Good guess!")
        else:
            print("❌ Wrong guess!")
            attempts_left -= 1

    else:
        # If loop ends without break (player loses)
        print("\n💀 Game Over! The word was:", word_to_guess)

# Run the game
if __name__ == "__main__":
    hangman()
