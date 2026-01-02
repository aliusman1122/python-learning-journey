#Exercise no: 1    ______whilelopp______(espacially use when we have to take user input)
print("_____________Enter the loop____________")
"""age = int(input("Enter your age: "))
while age>=18:
    print("you can vote")
    age = int(input("Enter your age: "))
else:
    print("you are too young to vote")"""
    
#Exercise no: 2
"""degree = input("Enter you Degree: ")
experience = int(input("Enter your experience: "))
age = int(input("Enter your age: "))
while degree =="BSCS" or age >=18 and experience >= 2:
    print("Student should be hired for Job")
    degree = input("Enter you Degree: ")
    experience = int(input("Enter your experience: "))
    age = int(input("Enter your age: "))
else:
    print("student is not eligible for job")"""

#Exercise no: 03     _____forloop_____(espacially use for multiple running)
"""x =11
for counter in range(3,x,3):
    print(counter)"""

#Exercise no: 04
"""for x in range(5):
    print(x)
"""
#Exercise no: 05
"""words = input("Enter the word that you like to print for multiple running: ")
no =int(input("Enter the number hoe many yu want to type word: "))
for x in range(no):
    print(words)
print("Nice Working Bro")"""
#Exercise no: 06       _____nestedloops_____
"""number = int(input("Enter the number: "))
for x in range(number):
    print(x,end="") #if we want to print in single line"""

#Exercise no: 07
"""number = int(input("Enter the number: "))
for y in range(3):
    for x in range(number):
        print(x,end="")
    print()"""
#Exercise no:08
 
"""row = int(input("Enter the rows: "))
columns = int(input("Enter the columns: "))
symbol =input("Enter the Symbol: ")
for i in range(row):
    for j in range(columns,0,-1):
        print(symbol,end="")
    print()"""
#Exercise no: 09
"""rows=5
for i in range(1,rows+1):
    print("*"*i)"""
    
#Exercise no: 10
"""rows =int(input("Enter the no of rows: "))
column =int(input("Enter the no of column: "))
symbol =(input("Enter the no of symbol which you want to put in triangle: "))
for i in range(rows+1):
    for x in range(column-1):
        print(x*symbol)
    print()"""