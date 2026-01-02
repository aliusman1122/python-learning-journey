#Exception = an event that interrupts the flow of program
            # (ZeroDivisionError = 1/0,TypeError=1+"1",ValueError=int("ali"))
            # 1.try 2.except 3.finally
try:
    num=int(input("enter the num: "))
    print(1/num)
# except ZeroDivisionError:
#     print("num can not be diveide by 0 idiot")
# except TypeError:
#     print("please enter only number")
except Exception:
    print("something went wrong")
finally:
    print("Do some clean here")    

