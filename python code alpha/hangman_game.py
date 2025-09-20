import random

# ---------------------------
# 🎯 STEP 1: Setup
# ---------------------------
words = ["apple", "banana", "grape", "orange", "mango"]
secret_word = random.choice(words)  # pick a random word

# Create progress list with underscores
progress = ["_"] * len(secret_word)

# Keep track of guesses
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("🎮 Welcome to Hangman!")
print("Guess the word letter by letter.")
print(f"You have {max_wrong_guesses} chances. Good luck!\n")

# ---------------------------
# 🎯 STEP 2: Main Game Loop
# ---------------------------
while wrong_guesses < max_wrong_guesses and "_" in progress:
    print(" ".join(progress))  # show current word progress
    print(f"❌ Wrong guesses: {wrong_guesses}/{max_wrong_guesses}")
    print(f"📜 Letters guessed so far: {', '.join(guessed_letters)}\n")

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter a single letter only.\n")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter. Try again.\n")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        # Reveal guessed letter in the correct positions
        for index, letter in enumerate(secret_word):
            if letter == guess:
                progress[index] = guess
        print(f"✅ Good guess! '{guess}' is in the word.\n")
    else:
        wrong_guesses += 1
        print(f"❌ Sorry, '{guess}' is not in the word.\n")

# ---------------------------
# 🎯 STEP 3: Game Over
# ---------------------------
if "_" not in progress:
    print("🎉 Congratulations! You guessed the word:", secret_word)
else:
    print("💀 Game Over! The word was:", secret_word)