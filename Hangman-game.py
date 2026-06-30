import random

words = ["python", "coding", "computer", "program", "developer"]

word = random.choice(words)
guessed = ""
attempts = 6

print("Welcome to Hangman!")

while attempts > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("\nWord:", display)

    if display == word:
        print("You Win!")
        break

    guess = input("Guess a letter: ").lower()

    if guess in guessed:
        print("Already guessed")
    elif guess in word:
        guessed += guess
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong! Attempts left:", attempts)

else:
    print("You Lose! Word was:", word)