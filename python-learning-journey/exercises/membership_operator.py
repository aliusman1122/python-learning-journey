#membership operator = use to test wether a value or variable is found in sequence 
#(string,list,tuple,set or dictionary)  1. in       2. not in
#Exercise no: 01
# name=input("Enter the name: ")
# brothers ={"umar","abubakar","usman","ali"}
# if name in brothers:
#     print(f"{name} is brother")
# else:
#     print(f"{name} is not brother")
#Exercise no: 02
# grades={"usman":"A",
#        "ali":"B",
#        "haseeb":"C",
#        "lateef":"D"}
# student = input("Enter the name of student: ")
# if student in grades:
#     print(f"{student} grade is {grades[student]}")
# else:
#     print(f"{student} is not found")
#Exercise no: 03
# email="tricodepk.ubl_ij"
# if "@" in email and "_" in email:
#     print("valid email")
# else:
#     print("invalid email")
#Exercise no: 04
name="QUAID E AZAM"
letter=input("Guess the letter in secret word: ").upper()
if letter not in name:
    print(f"{letter} is not found.")
else:
    print(f"there is a {letter}")