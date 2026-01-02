import random
#__________rock paper scissor____________
options=("rock","paper","scissor")
isRunning=True
while isRunning:
    player=0
    computer=random.choice(options)
    while player not in options:
        player=input("Enter any(rock,paper,scissor): ").lower()
    print(f"Player: {player}")
   # print("System: ",end="")
    print(f"System: {computer}")
    if player==computer:
        print("its a tie")
    elif player=="rock" and computer=="scissor":
        print("you win")
    elif player=="paper" and computer=="rock":
        print("you win")
    elif player=="scissor" and computer=="paper":
        print("you win")
    else:
        print("yoy lose")
    if not input("play again(y/n: )").lower()=="y":
        isRunning=False
print("Thank you for playing")
    