from random_word import RandomWords

r = RandomWords()

secret_word = r.get_random_word()
points = 0
lives = 3
guessed_letters = []

print("Welcome to the word guessing game!")
print(f"The word has {len(secret_word)} letters.")

while lives > 0:
    user = input("\nGuess a letter: ").lower()

    if user in secret_word:
        print(f"Correct! '{user}' is in the word.")
        points += 1
        guessed_letters.append(user)
    else:
        lives -= 1
        points -= 1
        print(f"Wrong! You have {lives} lives left.")

    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print(display_word)
    print(f"Points: {points}")

    
    if "_" not in display_word:
        print("Congratulations! You won!")
        break

if lives == 0:
    print(f"Game over! The word was: {secret_word}")