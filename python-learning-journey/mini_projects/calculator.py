print("________________Python Calculator__________________\n")
operator = input("Enter the operator (*,/,+,-): ")
num1 =float(input("Enter the num 1: "))
num2 =float(input("Enter the num 2: "))
if operator =="+":
   result=num1+num2
   print(round(result,2))
elif operator =="-":
    result=num1-num2
    print(round(result,2))
elif operator =="*":
    result=num1*num2
    print(round(result,2))
elif operator =="/":
    result=num1/num2
    print(round(result,4))
else:
    print(f"{operator} is invalid operator.")