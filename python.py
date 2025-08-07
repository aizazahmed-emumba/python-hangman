import random

def display_hangman(incorrect_guesses):
    stages = [
        """
           ------
           |    |
           |    
           |    
           |    
           |    
        --------
        """,
        """
           ------
           |    |
           |    O
           |    
           |    
           |    
        --------
        """,
        """
           ------
           |    |
           |    O
           |    |
           |    
           |    
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|
           |    
           |    
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |    
           |    
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |   /
           |    
        --------
        """,
        """
           ------
           |    |
           |    O
           |   /|\\
           |   / \\
           |    
        --------
        """
    ]
    return stages[incorrect_guesses]

def select_word():
    words = [
        "python", "hangman", "computer", "programming", "challenge",
        "development", "algorithm", "variable", "function", "object",
        "keyboard", "monitor", "software", "hardware", "internet",
        "database", "network", "security", "machine", "learning"
    ]
    return random.choice(words).upper()

def display_word(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()

def hangman_game():
    print("Welcome to Hangman!")
    print("=" * 40)
    
    # Game setup
    secret_word = select_word()
    guessed_letters = set()
    incorrect_guesses = 0
    max_incorrect = 6
    
    while incorrect_guesses < max_incorrect:
        print("\n" + display_hangman(incorrect_guesses))
        print(f"\nWord: {display_word(secret_word, guessed_letters)}")
        print(f"Incorrect guesses: {incorrect_guesses}/{max_incorrect}")
        
        if guessed_letters:
            print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        
        if all(letter in guessed_letters for letter in secret_word):
            print(f"\n🎉 Congratulations! You won! The word was: {secret_word}")
            break
        
        while True:
            guess = input("\nGuess a letter: ").upper().strip()

            if len(guess) != 1:
                print("Please enter only one letter.")
                continue
            elif not guess.isalpha():
                print("Please enter a valid letter.")
                continue
            elif guess in guessed_letters:
                print("You already guessed that letter. Try again.")
                continue
            else:
                break
        
        guessed_letters.add(guess)
        
        if guess in secret_word:
            print(f"Correct! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Incorrect! '{guess}' is not in the word.")
    
    if incorrect_guesses >= max_incorrect:
        print("\n" + display_hangman(incorrect_guesses))
        print(f"\n💀 Game Over! You've been hanged!")
        print(f"The word was: {secret_word}")
    
    play_again = input("\nWould you like to play again? (y/n): ").lower().strip()
    if play_again == 'y' or play_again == 'yes':
        hangman_game()
    else:
        print("Thanks for playing Hangman!")

if __name__ == "__main__":
    hangman_game()