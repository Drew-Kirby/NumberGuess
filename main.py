import random

playing = True

while playing is True:
    num = random.randint(1, 100)
    correct = False

    print("Welcome to the Number Guessing Game!")
    difficulty = input("Please choose a difficulty (Easy, Medium, Hard): ")

    if difficulty.lower() == 'easy':
        guesses = 10
    elif difficulty.lower() == 'medium':
        guesses = 5
    elif difficulty.lower() == 'hard':
        guesses = 3
    else:
        guesses = 10
        print("Invalid difficulty, setting difficulty to easy by default.")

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
                print(f"Sorry, you ran out of guesses! The number was {num}.")
                break
            else:
                if guess > num:
                    print("Too High!")
                elif guess < num: 
                    print("Too Low!")
                print(f"Incorrect, try again. Guesses Left ({guesses})")
                guess = input()
                continue
        elif guess == num:
            print(f"Congratulations, you guessed correctly! The number was {num}.")
            correct = True
            break
    
    replay = input("Would you like to play again? (yes/no): ")
    if replay.lower() == "yes":
        pass
    elif replay.lower() == "no":
        playing = False
    else:
        print("Invalid answer, game shutting down.")
        playing = False