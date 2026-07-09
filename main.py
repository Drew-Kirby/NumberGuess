import random

num = random.randint(1,100)
correct = False

print("Welcome to the Number Guessing Game!")
difficulty = input("Please choose a difficulty (Easy, Medium, Hard): ")

if difficulty.lower() == 'easy':
    guesses = 10
elif difficulty.lower() == 'medium':
    guesses = 5
elif difficulty.lower() == 'hard':
    guesses = 3

guess = input("Take a guess at the number!: ")

while correct is False:
    if guess.isdigit() is True:
        guess = int(guess)
    elif guess.isdigit() is False:
        print("Please enter a valid integer!")
        guess = input()
        continue

    if guess != num:
        guesses -= 1
        if guesses == 0:
            print("Sorry, you ran out of guesses!")
            break
        else:
            print(f"Sorry, try again. Guesses Left ({guesses})")
            guess = input()
            continue
    elif guess == num:
        print(f"Congratulations, you guessed correctly! The number was {num}")
        correct = True
        break
