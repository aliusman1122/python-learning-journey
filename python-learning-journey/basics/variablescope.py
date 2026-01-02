# variable scope = where the variable is visible and acessible
# scope resolution = order: (LEGB) local -> enclosed -> global -> build_in 
#Exercise no: 01
# def fun1():
#     a=3   #enclosed variable
#     #print(a)
#     def fun2():
#         #a=2
#         print(a)
#     fun2()
# fun1()
#Exercise no: 02
# def fun1():
#    # a=3   #local 
#     print(a)
# def fun2():
#    # a=2   #local 
#     print(a)
# a=8         #global 
# fun2()
# fun1()
#Exercise no: 03
from math import e
def func1():
    print(e)
#e=3   #global 
func1()