# multiple_inheritance = inherit from  more than one parent class
#                         C(A,B)
                        
# multilevel_inheritance = inherit from a parent which inherits from another parent
#         C(B)<-B(A)<-A
class Animal:
   
    def eat(self):
        print("this animal is eating")
    def sleep(self):
        print("this animal is sleepind")
class prey(Animal):
    def flee(self):
        print("this animal is fleeing")
class predator(Animal):
    def hunt(self):
        print("this animal is hunting")
class Rabit(prey):
    pass
class Hawk(predator):               #multilevel inheritance
    pass
class Fish(predator,prey):          #multiple inheritance
    pass
rabit=Rabit()
hawk=Hawk()
fish=Fish()
rabit.flee()
rabit.eat()
rabit.sleep()