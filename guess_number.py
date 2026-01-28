import random
num = random.randint(1, 100)
while True:
    guess = input(
        "Guess the number between 1 and 100 (or type 'exit' to quit): ")
    if guess.lower() == 'exit':
        print("Thanks for playing!")
        break
    elif not guess.isdigit():
        print("Please enter a valid number.")
        continue
    elif int(guess) < num:
        print("Too low! Try again.")
    elif int(guess) > num:
        print("Too high! Try again.")
    else:
        print("Congratulations! You've guessed the number.")
        break
