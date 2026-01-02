#__name__=="__main__" : (this script can tbe imported and run stand alone)
#function and classes in this module  can be reused without  the main block of code executing
#good practice (avoid unintended execution,help readability,leaves no global variable)
#Exercise no: 01
import hello
#Exercise no:02
#calculator.py
# def add(a,b):
#     return a+b
# print("hello")
# if __name__=="__main__":
#     print(add(2,3))
#Exercise no: 03
print("now we are inside the test.py")
message=hello.greet("osman")
print(message)