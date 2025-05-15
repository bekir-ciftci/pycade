import random

def get_random_word():
    words = ['python', 'programming', 'hangman', 'challenge', 'computer', 'terminal', 'developer', 'function']
    return random.choice(words)

def display_hangman(tries):
    stages = [
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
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
           |   |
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
               |
               |
               |
               |
        --------
        """
    ]
    return stages[tries]

def hangman():
    word = get_random_word()
    word_letters = set(word)
    guessed_letters = set()
    tries = 6

    print("🤖 Welcome to Hangman! Guess the word before the man is hanged! 🤞\n")

    while tries > 0 and len(word_letters) > 0:
        print(display_hangman(tries))
        print(f"Word: {' '.join([letter if letter in guessed_letters else '_' for letter in word])}")
        print(f"Guessed letters: {' '.join(sorted(guessed_letters))}")
        print(f"Tries left: {tries}\n")

        guess = input("🔤 Guess a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("❗ Please enter a single alphabetic character.\n")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter. Try again.\n")
            continue

        if guess in word_letters:
            word_letters.remove(guess)
            guessed_letters.add(guess)
            print("✅ Good guess!\n")
        else:
            tries -= 1
            guessed_letters.add(guess)
            print("❌ Wrong guess!\n")

    if tries == 0:
        print(display_hangman(tries))
        print(f"😵 You lost! The word was: {word}")
    else:
        print(f"🎉 Congrats! You guessed the word: {word}")

if __name__ == "__main__":
    hangman()
