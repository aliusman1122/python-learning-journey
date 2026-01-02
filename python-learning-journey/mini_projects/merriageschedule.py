print("______________Merriage Schedule________________")
isClass_input =input("do yu have class(yes,no): ").lower().strip()
if isClass_input not in ["yes","no"]:
    print("Please enter the input only in form of yes and no")
else:
    _isClass = isClass_input=="yes"
    try:
        temp = float(input("please tell me temprature: "))
        if temp>=40 and _isClass:
            print("its too hot")
            print("impossible")
        elif temp<=0 and _isClass:
            print("its too cold")
            print("impossible")
        elif 0<temp<=40 and not _isClass:
            print("I will some inshallah and enjoy your merriage ceremony")
        elif temp<=0 and not _isClass:
            print("its too cold")
            print("but i try my best")
        elif temp>=40 and not _isClass:
            print("its too hot")
            print("but i try my best")
        else:
            print("Invalid input")
    except ValueError:
         print("Invalid input: Please enter numbers only for temperature")