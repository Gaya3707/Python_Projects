import random

print('Welcome to the Number Guessing Game')
print('Please select a number between 1 to 100')

guessed_number = random.randint(1,100)
attempts = 0

while True:
    guess = int(input('Enter your guess: '))
    attempts += 1

    if guess < guessed_number:
        print('Low! Try again.')
    elif guess > guessed_number:
        print('High! Try again.')
    else:
        print(f'Correct! You guessed the number in {attempts} attempts.')