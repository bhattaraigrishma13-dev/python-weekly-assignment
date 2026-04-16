import random
number = random.randint(1,50)
attempts =7
print("Welcome to the Number Guessing game!")
print("Guess a number between 1 and 50")
print("You have 7 attempts\n")
for i in range(1,attempts +1):
    guess = int(input(f"Attempt {i}: Enter your guess: "))
    if guess == number:
        print("hurray correct! You guessed the number!")
        break
    elif guess > number:
        print("Too high!")
    else:
        print("Too low!")
else:
    print("\n Better luck next time!")
    print("The correct number was:", number)
