# Exercise 4: Number Guessing Game
# Allow the user to guess a secret number using a while loop.

secret_number = 35

while True:
    guess = int(input("Guess the number: "))

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("Correct! You guessed the number.")
        break
