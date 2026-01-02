print("___________Compound Interest Calculator___________")
#Exercise no: 1
cash=0
rate=0
time=0
while cash <=0:
    cash = int(input("Enter the amount: "))
    if cash <=0:
        print("Cash should not be negative")
   
while rate <=0:
    rate = int(input("Enter the rate: "))
    if rate<=0:
         print("rate should not be negative")
while time<=0:
    time = int(input("Enter the time: "))   
    if time<=0:
         print("time should not be negative")
total = cash*pow((1+rate/100),time)
print(f"Balance after {time} years: {total:.2f}$")

#Exercise no: 2
package=0
rate =0
time=0
while True:
    package=float(input("Enter your package  on which you want to find interest: "))
    if package<=0:
        print("package sould not be 0 and less than 0")
    else:
        break
while True:
    rate=float(input("Enter the rate of interest: "))
    if rate<=0:
        print("rate should not be 0 or less than 0")
    else:
        break
while True:
    time =int(input("enter the time in years: "))
    if time<=0:
        print("time should not be 0 or _tive")
    else:
        break
total = package*pow((1+rate/100),time)
print(f"your balance in {time} is {total:.2f}$")