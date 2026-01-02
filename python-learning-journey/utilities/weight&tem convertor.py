"""print("_________________python weightconvertor_____________________\n")
weight = float(input("Enter the weight: "))
type = input("weight is in kilogram or pounds (kg & lps): ")
if type =="kg":
    weight*=2.205
    type ="lps"
    print(f"weight is {round(weight,2)} {type}.")
elif type =="lps":
    weight/=2.205
    type = "kg"
    print(f"weight is {round(weight,2)} {type}.")
else:
    print(f"{type} is invalid scale")
"""

print("\n")
"""print("_________________python temprature convertor__________________\n")
temp = float(input("Enter the Temprator: "))
scale =input("temprature is in kelvin or celcius or farenheit (K,C & F): ")
reqscale =input("your need kelvin or celcius or farenheit (K,C,F): ")
if scale =="C" and reqscale =="F":
    temp=(temp*1.8)+32
    print(f"temprature is: {round(temp,2)} F")
elif scale =="C" and reqscale =="K":
    temp=temp+273.15
    print(f"temprature is: {round(temp,2)} K")
elif scale =="F" and reqscale =="C":
    temp =(temp-32)*5/9
    print(f"temprature is: {round(temp,2)} C")
elif scale =="F" and reqscale =="K":
    temp=(temp-32)*5/9+273.15
    print(f"temprature is: {round(temp,2)} K")
elif scale =="K" and reqscale =="C":
    temp=temp-273.15
    print(f"temprature is: {round(temp,2)} C")
elif scale =="K" and reqscale =="F":
    temp=(temp-273.15)*9/5+32
    print(f"temprature is: {round(temp,2)} F")
else:
    print(f"{scale} is invalid scale.")"""
