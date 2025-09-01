print("Welcome! To rock paper scissors game:")
import random
computerchoice=random.choice(["rock", "paper", "scissors"])
userchoice=input("Enter Your Choice:")
if userchoice==computerchoice:
    print("Its a Tie!!")
elif userchoice=="rock" and computerchoice=="scissors":
    print("you won")
    print("computer choice:", computerchoice)
elif userchoice=="scissors" and computerchoice=="rock":
    print("you lost")
    print("computer choice:", computerchoice)
elif userchoice=="paper" and computerchoice=="rock":
    print("you won")
    print("computer choice:", computerchoice)
elif userchoice=="rock" and computerchoice=="paper":
    print("you lost")
    print("computer choice:", computerchoice)
elif userchoice=="scissors" and computerchoice=="paper":
    print("you won")
    print("computer choice:", computerchoice)
elif userchoice=="paper" and computerchoice=="scissors":
    print("you lost")
    print("computer choice:", computerchoice)
    