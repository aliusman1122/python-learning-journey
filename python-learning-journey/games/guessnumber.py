import random
print("________________Python GuessingNumber Game________________\n")
lower_num=1
higher_num=100
answer=random.randint(lower_num,higher_num)
isrunnig=True
guesses=0
print(f"Enter thr number between {lower_num} or {higher_num}: ")

while isrunnig:
    guess=input("Enter your Guess: ")
    if guess.isdigit():
        pass
        guess=int(guess)
        guesses+=1
        if guess<lower_num or guess>higher_num:
            print("Number is out of range")
            print(f"Enter thr number between {lower_num} or {higher_num}: ")
        elif guess>answer:
            print("Number is too big")
        elif guess<answer:
            print("Number is too small")
        else:
            print(f"CORRECT! answer is {answer}")
            print(f"Number of Guesses: {guesses}")
            isrunnig=False
    else:
        print("Invalid guess")
        print(f"Enter thr number between {lower_num} or {higher_num}: ")
        