# polymorphism = greek word that means to have many form and faces
#                 poly=many
#                 morphe=faces
#                 Two ways to achieve polymorphism
#                 1.Inheritance = an obj could be treated of the same type of the parent class
                  #   Inheritance polymorphism → Child inherits from parent (Shape → Circle)
#                 2."Duck typing" = object must have attributes and methods
                  #   Duck typing polymorphism → Class inherit kare ya na kare,
                  #   bas required method (like area) ho, to chalega.
# Exercise no: 01
# from abc import ABC,abstractmethod
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius=radius
#     def area(self):
#        return 3.14*self.radius**2
        
        
# class Square(Shape):
#     def __init__(self,length):
#         self.length=length
#     def area(self):
#        return self.length**2
    
# class Triangle(Shape):
#     def __init__(self,base,length):
#         self.base=base
#         self.length=length
#     def area(self):
#        return self.base*self.length*0.5
# class Pizza(Circle):
#     def __init__(self,topping,radius):
#         self.topping=topping
#         super().__init__(radius) 
    
# shapes=[Circle(4),Square(5),Triangle(4,5),Pizza("pepproni",12)]   
# for shape in shapes:
#     print(f"{shape.area()}cm2")
#Exercise no: 02
class Animal:
    is_live=True
class Dog(Animal):
    def speak(self):
        print("woof")
class Cat(Animal):
    def speak(self):
        print("meon")
class Car:
    is_live=False
    def speak(self):
        print("hown")
        
animals=[Dog(),Cat(),Car()]
for animal in animals:
    animal.speak()
    print(animal.is_live)
    print("************")