#modules = file contain code yu want to include in your program
#         use import to include "modules" (build_in or your own)
#         useful to breakup large program reuseable separate files.

#print(help("modules"))
#import math
#import math as v
#from math import pi
#from math import e
# import math
# a,b,c,d,e=1,2,3,4,5
# print(math.e**a)
# print(math.e**b)
# print(math.e**c)
# print(math.e**d)
# print(math.e**e)
import example
print(f"value of pi is: {example.pi}")
print(f"value of square of 4 is: {example.square(4)}")
print(f"value of cube of 3 is: {example.cube(3)}")
print(f"value of circumference of radius (4) is: {example.circumference(4)}")
print(f"value of area of radius 5 is: {example.area(5)}")