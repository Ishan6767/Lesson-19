print("Welcome to Number Guessing Game:")
print("Guess A Number Between 1 TO 12")
import random
computerchoice = random.randint(1,12)
userguess=int(input("Enter The Guess:"))
if userguess==computerchoice:
    print("YOU! WON!")
else:
    print("computer WON but you LOST!")
    print("computer guess:", computerchoice)