#functions
#Exercise no: 01
"""def happy_birthday():
    print("happy birthday to you")
    print("you are old")
    print("happy birthday to you")
happy_birthday()"""
#Exercise no: 02
"""def happy_birthday(name,age):
    print(f"happy birthday to {name}")
    print(f"you are {age} years old")
    print("happy birthday to you")
print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ")
happy_birthday("osman",22)
print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ")
happy_birthday("ali",18)
print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ")
happy_birthday("umar",35)
print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ")
happy_birthday("abubakar",27)"""
#Exercise no:03
"""def chart(name,bill,duedate):
    print(f"hey {name},hope you are fine.\nyour bill is {bill}$ and\n its duedate is {duedate}.")
chart("umar",100.00,"01/01")
print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ")
chart("abubakar",150.00,"02/10")
print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ")
chart("osman",120.00,"10/02")
print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ ")
chart("ali",350.00,"02/09")"""
#Exercise no:04
"""def full_name(first_name,last_name):
    first_name=first_name.capitalize()
    last_name=last_name.capitalize()
    return first_name+" "+last_name
create_name=full_name("muhammad","usman")
print(create_name)"""
#Exercise no:05
def add(a,b):
    z=a+b
    return z
def sub(a,b):
    z=a-b
    return z
def mul(a,b):
    z=a*b
    return z
def div(a,b):
    z=a/b
    return z
print(add(2,3))
print(sub(2,3))
print(mul(2,3))
print(round(div(2,3),1))