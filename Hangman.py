import random

stages = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """
]

word_list = ["python", "hangman", "developer", "programming", "engineer"]
chosen_word = random.choice(word_list)

display = ["_"] * len(chosen_word)
lives = 5
guessed_letters = []

print("Welcome to Hangman")

while lives > 0 and "_" in display:
    print(stages[5 - lives])
    print(" ".join(display))
    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("Already guessed")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                display[i] = guess
    else:
        lives -= 1
        print("Wrong guess")

if "_" not in display:
    print("You Win!")
else:
    print(stages[-1])
    print("You Lose!")
    print("Word was:", chosen_word)
