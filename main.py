import random

playing = True

while playing == True:
    # Creating list of words
        words = ["morality", "justice", "rationality", "peace", "war", "society", "utilitarianism"]

        # selecting a random word from the list
        secret_word = random.choice(words)

        # Hiding the secret word with "X" symbol
        hidden_word = ["X"] * len(secret_word)

        # limiting incorrect guesses to 6
        max_attempts = 6
        incorrect_guesses = 0
        guessed_letters = []  # Tracking letters the player already tried

        print("Welcome to Hangman!")
        print(f"The word has {len(secret_word)} letters.")

        # Main game loop
        while incorrect_guesses < max_attempts and "X" in hidden_word:
            print(f"\nWord to guess: {" ".join(hidden_word)}")
            print(f"Remaining lives: {max_attempts - incorrect_guesses}")
            print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")

            # User input for the letter
            guess = input("Guess a letter: ").lower().strip()

            # Input Validation
            if len(guess) != 1 or not guess.isalpha():
                print("Please enter a single valid letter.")
                continue

            # Checking if the letter was already guessed
            if guess in guessed_letters:
                print(f"You already guessed '{guess}'. Try a different letter.")
                continue

            # Adding to the tracked guesses
            guessed_letters.append(guess)

            # Checking if the guess is in the secret word
            if guess in secret_word:
                print(f"Good job! '{guess}' is in the word.")
                # Update the display list with the correct letter at all its positions
                for index, letter in enumerate(secret_word):
                    if letter == guess:
                        hidden_word[index] = guess
            else:
                print(f"Sorry, '{guess}' is not in the word.")
                incorrect_guesses += 1

        # Game over handling
        print("\nGame Over")
        if "X" not in hidden_word:
            print(f"Congratulations! You guessed the word: {secret_word}")
        else:
            print(f"You ran out of tries! The word was: {secret_word}")

        if input("Play again? (y/n): ").lower() != "y":
            playing = False
            print("Thanks for playing! Goodbye!")
        else:
            print("\nStarting a new game...\n")

        