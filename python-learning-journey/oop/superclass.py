class Shape:
    def __init__(self,color,is_filled):
        self.color=color
        self.is_filled=is_filled
    def describe(self):
        print(f"it is {self.color} and {'filled' if self.is_filled else 'not_filled'}")
class Circle(Shape):
    def __init__(self,color,is_filled,radius):
        super().__init__(color,is_filled)
        self.radius=radius
    def describe(self):
        print(f"its area is {3.14*self.radius*self.radius}")    #function override
        super().describe()
class Square(Shape):
    def __init__(self,color,is_filled,width):
        super().__init__(color,is_filled)
        self.width=width
    def describe(self):
        print(f"its area is {self.width*self.width}")    #function override
        super().describe()
class Triangle(Shape):
    def __init__(self,color,is_filled,width,length):
        super().__init__(color,is_filled)
        self.width=width
        self.length=length
    def describe(self):
        print(f"its area is {self.width*self.width*self.length}")    #function override
        super().describe()
circle=Circle(color="red",is_filled=True,radius=5)
square=Square(color="blue",is_filled=False,width=12)
triangle=Triangle(color="black",is_filled=True,width=10,length=5)
print("******************")
print("******Circle******")
print(circle.radius)
print(circle.color)
print(circle.is_filled)
circle.describe()

print("******************")
print("******Square******")
print(square.width)
print(square.color)
print(square.is_filled)
square.describe()
print("******************")
print("*****Triangle*****")
print(triangle.width)
print(triangle.length)
print(triangle.color)
print(triangle.is_filled)
triangle.describe()
print("******************")
print("******************")