import random

# 5 predefined words
words = ["python", "code", "game", "laptop", "mouse"]

# Random ah oru word select pannu
word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("Welcome to Hangman Game!")
print("Guess the word, one letter at a time.")
print("_ " * len(word))

# Game loop
while wrong_guesses < max_wrong:
    print(f"\nWrong guesses left: {max_wrong - wrong_guesses}")
    guess = input("Enter a letter: ").lower()

    # Already guess pannita letter ah?
    if guess in guessed_letters:
        print("Indha letter ah already try pannita!")
        continue

    guessed_letters.append(guess)

    # Correct ah thappa nu check pannu
    if guess in word:
        print("Correct! Super!")
    else:
        wrong_guesses += 1
        print("Wrong! Thappu guess.")

    # Ippo word eppadi irukku nu kaatu
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    print(display)

    # Win aayitiya nu check pannu
    if all(letter in guessed_letters for letter in word):
        print(f"\nCongratulations! You guessed the word: {word}")
        break
else:
    print(f"\nGame Over! The word was: {word}")

print("Thanks for playing!")
