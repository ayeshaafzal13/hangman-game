# HANGMAN GAME - Classic Word Guessing Game
# Python Project - Day 42

import random

# Predefined word list
WORDS = ["python", "developer", "programming", "hangman", "computer", 
         "science", "software", "challenge", "learning", "project"]

def display_hangman(wrong_guesses):
    """Display hangman stages based on wrong guesses"""
    stages = [
        """
           -----
           |   |
               |
               |
               |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
               |
               |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
               |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
               |
        --------
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
               |
        --------
        """
    ]
    return stages[wrong_guesses]

def play_hangman():
    """Main game function"""
    
    # Select random word
    word = random.choice(WORDS).lower()
    word_letters = set(word)
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 6
    
    print("\n" + "=" * 50)
    print("     🎯 HANGMAN GAME")
    print("=" * 50)
    print(f"\n💡 Hint: The word has {len(word)} letters")
    print("\nYou have 6 wrong guesses allowed. Good luck!\n")
    
    while wrong_guesses < max_wrong:
        # Show current progress
        display_word = []
        for letter in word:
            if letter in guessed_letters:
                display_word.append(letter)
            else:
                display_word.append("_")
        
        print(display_hangman(wrong_guesses))
        print("\n📝 Word: " + " ".join(display_word))
        print(f"❌ Wrong guesses: {wrong_guesses}/{max_wrong}")
        print(f"📌 Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        
        # Check if won
        if "_" not in display_word:
            print("\n" + "=" * 50)
            print("🎉 CONGRATULATIONS! YOU WON! 🎉")
            print(f"The word was: {word.upper()}")
            print("=" * 50)
            break
        
        # Get user guess
        guess = input("\n🔤 Enter a letter: ").lower()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter!")
            continue
        
        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try another!")
            continue
        
        guessed_letters.add(guess)
        
        # Check if guess is correct
        if guess in word_letters:
            print(f"✅ Good guess! '{guess}' is in the word!")
        else:
            wrong_guesses += 1
            print(f"❌ Wrong guess! '{guess}' is not in the word.")
    
    # Game over
    if wrong_guesses == max_wrong:
        print(display_hangman(wrong_guesses))
        print("\n" + "=" * 50)
        print("💀 GAME OVER! YOU LOST! 💀")
        print(f"The word was: {word.upper()}")
        print("=" * 50)
    
    # Play again
    play_again = input("\n🔄 Play again? (y/n): ").lower()
    if play_again == 'y':
        play_hangman()
    else:
        print("\n👋 Thanks for playing! Goodbye!")

if __name__ == "__main__":
    play_hangman()