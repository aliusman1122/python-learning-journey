#Inheritance = allow a class to inherit attribute  and methods from the other class 
                # help with code reuseability and extensibility
                # class child/sub(parent/super)f
                
class Animal:
    def __init__(self,name):
        self.name=name
        self.is_live=True
    def eat(self):
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is sleeping")  
class Dog(Animal):
    def speak(self):
        print("woof")
class Cat(Animal):
    def speak(self):
        print("meaoon")
print("***********")
dog=Dog("jaki")
print(dog.name)
print(dog.is_live)
dog.eat()
dog.sleep()
dog.speak()
print("***********")
cat=Cat("billo")
print(cat.name)
print(cat.is_live)
cat.eat()
cat.sleep()
cat.speak()