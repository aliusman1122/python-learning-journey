#Simple calling (no @property method use)
# class circle:
#     def __init__(self,radius):
#         self.radius=radius
#     def area(self):
#         return 3.14*self.radius**2
# c=circle(3)
# print(c.area())
                        #Exercise no: 01
# class circle:
#     def __init__(self,radius):
#         self.radius=radius
#     @property                       #@property means: “Treat this function like a variable.”
#     def area(self):
#         return 3.14*self.radius**2
# c=circle(3)
# print(c.area)
                        #Exercise no: 02
# class Empoyee:
#     def __init__(self,salary):
#         self.salary=salary
#     @property
#     def show_salary(self):
#         return self.salary
#     @show_salary.setter
#     def show_salary(self,value):
#         if value<0:
#             print("salary can not be less than zero")
#         else:
#             self.salary=value
# s=Empoyee(200)
# print(s.show_salary)
# print("********")
# s.show_salary=2000
# print(s.show_salary)
# print("********")
# s.show_salary=-20000

                        #Exercise no: 03
class Rectangle:
    def __init__(self,width,lenght):
        self.width=width
        self.lenght=lenght
    @property
    def get_width(self):
        return self.width
    @property
    def get_length(self):
        return self.lenght
    @get_width.setter
    def get_width(self,value):
        if value<0:
            print("width must be greater than zero")
        else:
            self.width=value
    @get_length.setter
    def get_length(self,value):
        if value<0:
            print("length must be greater than zero")
        else:
            self.lenght=value
    @get_width.deleter
    def get_width(self):
        del self.width
        print("width is deleted")
    @get_length.deleter
    def get_length(self):
        del self.lenght
        print("length is deleted")
rectangle=Rectangle(2,4)
print(rectangle.get_width)
print(rectangle.get_length)
print("******")
rectangle.get_width=20
rectangle.get_length=19
print(rectangle.get_width)
print(rectangle.get_length)
del rectangle.get_length
del rectangle.get_width
