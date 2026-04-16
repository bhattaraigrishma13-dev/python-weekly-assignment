import random
dice = random.randint(1,6)
guess = int(input("Guess the dice value (1-6):"))
if guess == dice:
    print("Hurray! Correct guess")
elif abs(guess - dice) == 1:
    print("Close guess")
else: 
    print("sadly! Wrong guess")
print("Dice value was:", dice)