import random

# small list of words
words = ["apple", "book", "chair", "table", "phone"]

# pick a random word
word = random.choice(words)

# create blanks
display = ["_"] * len(word)

attempts = 6
used = []

print("Welcome to Hangman!")
print("Word:", " ".join(display))

while attempts > 0 and "_" in display:
    guess = input("Enter a letter: ").lower()

    if guess in used:
        print("Already tried that letter.")
        continue

    used.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong! Attempts left:", attempts)

    print("Word:", " ".join(display))

if "_" not in display:
    print("You win! The word was:", word)
else:
    print("Game over! The word was:", word)

