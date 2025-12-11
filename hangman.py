import random

# Load words from file
def load_words(filename="words.txt"):
    with open(filename, "r") as file:
        words = [word.strip() for word in file.readlines()]
    return words

def hangman():
    words = load_words()
    word = random.choice(words)
    guessed = ["_"] * len(word)
    tries = 6
    guessed_letters = []

    print("Welcome to Hangman Game!\n")
    
    while tries > 0 and "_" in guessed:
        print("\nWord: " + " ".join(guessed))
        print(f"Tries left: {tries}")
        print(f"Guessed letters: {', '.join(guessed_letters)}")
        
        guess = input("Enter a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Enter a single letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct!")
            for idx, letter in enumerate(word):
                if letter == guess:
                    guessed[idx] = guess
        else:
            print("Wrong!")
            tries -= 1

    if "_" not in guessed:
        print("\nCongratulations! You guessed the word:", word)
    else:
        print("\nGame Over! The word was:", word)

if __name__ == "__main__":
    hangman()
