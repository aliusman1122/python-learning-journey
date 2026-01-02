print("_____________________Quiz Game___________________")
print("________You have Questions_________")
questions=(("Q1: palastine is first conqured by: "),
         ("Q2: palastine is 2ndly conqured by: "),
         ("Q3: istambol first name is: "),
         ("Q4: istambol last cristian emperor name is: "),
         ("Q5: istambol is conqured by: "))
options=(("A.Hazrat Abubakar Sidiqque(R.A)\nB.Hazrat Umar(R.A)\nC.Hazrat Usman(R.A)\nD.Hazrat Ali(R.A)"),
        ("A.NoorUdZanghi\nB.sultan Alp Arslan\nC.Salahudin ayubi\nD.sultan mehmet"),
        ("A.istambol\nB.islambol\nC.contustine\nD.custuntunia"),
        ("A.megadogh\nB.sikandar\nC.contustine\nD.ustad alfaton"),
        ("A.Hazrat Umar Farooq(R.A)\nB.sultan mehmet\nC.salahudine ayubi\nD.sultan ertugrul"))
gusses=[]
answers=("B","C","D","C","B")
question_num=0
scores=0
for question in questions:
    print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ")
    print(question)
    for option in options[question_num]:
        print(option,end="")
    guess=input("\nEnter (A,B,C,D): ").upper() 
    gusses.append(guess)
    if guess==answers[question_num]:
        print("CORRECT")
        scores+=1
    else:
        print("INCORRECT")
        print(f"{answers[question_num]} is the correct answer")
    question_num += 1
print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ \n")
print("             RESULTS                ")
print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ")
print("answer: ",end=" ")
for answer in answers:
    print(answer,end=" ")
print()  
print("guesses: ",end=" ")
for guess in gusses:
    print(guess,end=" ")
scores=int(scores/len(questions)*100)
print(f"\nyour score is: {scores}%")
    
#is tra b 2 tuples ko paralell chla saghty han
"""for i in range(len(qustion)): 
    print(qustion[i])
    print(option[i])
    print()"""



