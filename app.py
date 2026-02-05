import random

random_number = random.randint(1, 100)
number_guessed = False
number_of_user_guesses = 0

while number_guessed == False:
    user_guess = int(input("Guess the number between 1 and 100: "))
    if user_guess > 100:
        print("Please enter a valid number.")
    elif user_guess > random_number:
        number_of_user_guesses += 1
        print("Too high!")
    elif user_guess < random_number:
        number_of_user_guesses += 1
        print("Too low!")
    elif user_guess == random_number:
        number_of_user_guesses += 1
        print("Congratulations! You guessed the number in ",
              number_of_user_guesses, " guesses.")
        number_guessed = True
    else:
        print("Please enter a valid number.")
