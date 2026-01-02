# 1.positional   2. default   3.keyword   4.arbitrary
#2.default argument = default value for parameters
#default is use when the argument is omitted
#make the program more flexible and reduce the # of arguments
"""def net_price(list_price,discount=0,tax=0.05):
    return list_price*(1-discount)*(1+tax)
#print(net_price(500))
#print(net_price(500,0.1))
print(net_price(500,0.1,0))"""
#Exercise no: 01
"""import time
def count(end,start=0):
    for i in range(start,end+1):
        print(i)
        time.sleep(1)
    print("Done")
print(count(3))"""

#3.keyword argument,help in readiability
#order of argument doesn't matter.These arguments are preceeded by identifiers.
"""def respect(sir_name,first_name,last_name):
    print(f"{sir_name} {first_name} {last_name}")
respect("mr",last_name="osman",first_name="ali")
"""#Exercise no: 01
"""for i in range(0,11):
    print(i,end=" ")    #✨So yes: end=" " is a keyword argument of the print().
                        #function jo decide karta hai line ka end me kya print hoga."""
#Exercise no: 02
"""print("1","2","3","4","5","6","7",sep="-") #sep="-" bhi ek keyword argument hai jo print() ko batata hai:
                                           #main values ke darmiyan kya character dalun?"""
#Exercise no: 03
"""def get_number(countrycode,areacode,first,last):
    return f"{countrycode}-{areacode}-{first}-{last}"
cell_number=get_number(countrycode=+92,areacode=321,first=123,last=9098)
print(cell_number)"""
#4.arbitrary argument
#* args =allow you to pass non_key argument<tuple>
#** kwargs =allow you to pass keyword argument,<dictionary>
#           *unpacking operator
# def add(*args):
#     total=0
#     for arg  in args:
#         total+=arg
#     return total
# print(add(1,2,3))
#Exercise no: 01
# def display_name(*args):
#     for arg in args:
#         print(arg,end=" ")
# display_name("Mohammad ","Usman","Khalil")
# #Exercise no: 02
# def name(**kwargs):
#     #print(type(kwargs))
#     for kwarg in kwargs.values():
#         print(kwarg,end=" ")
# name(sir="mohammad",first="usman",last="khalil")
#Exercise no: 03
# def name(**kwargs):
#     #print(type(kwargs))
#     for key,value in kwargs.items():
#         print(f"{key}:{value}")
# name(sir="mohammad",first="usman",last="khalil")
#Exercise no: 04
# def uni_address(**kwargs):
#     #print(type(kwargs))
#     for key,value in kwargs.items():
#         print(f"{key}:{value}")
# uni_address(country="pakistan",
#              city="lahore",
#             town="green town",
#             street_no=2912,
#             residency_room=9)
#Exercise no: 05
def shopping_label(*args,**kwargs):
    for arg in args:
        print(arg,end=" ")
    print()
    for kwarg in kwargs.values():
        print(kwarg,end=" ")
    #print(type(kwargs))
    # print(f"{kwargs.get('country')}")
    # print(f"{kwargs.get('city')}")
    # print(f"{kwargs.get('residency_room')}")
shopping_label("Mohammad","Usman","Khalil","ottomans",
            country="pakistan",
            city="lahore",
            town="green town",
            street_no=2912,
            residency_room=9)


