import random


def choose_word():
    words = ["python", "code", "internship", "project", "chatbot", "computer", "programming"]
    return random.choice(words)


def display_word(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()


def main():
    print("\n--- Hangman Game ---\n")

    word = choose_word()
    guessed_letters = []
    attempts = 6

    while attempts > 0:
        print("Word:", display_word(word, guessed_letters))
        print("Attempts left:", attempts)

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.\n")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct!\n")
        else:
            print("Wrong!\n")
            attempts -= 1

        # Check if all letters guessed
        if all(letter in guessed_letters for letter in word):
            print("🎉 You guessed the word:", word)
            break

    else:
        print("❌ You lost! The word was:", word)


if __name__ == "__main__":
    main()