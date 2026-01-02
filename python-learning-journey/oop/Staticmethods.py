# Feature	                Instance Method	                    Static Method
# Belongs to	            Object (instance)	                Class itself
# Needs self	            ✅ Yes	                           ❌ No
# Accesses object data	    ✅ Yes	                           ❌ No
# Use case	                Object-specific behavior	         Helper/utility functions
# Called by	                object.method()	                     Class.method() or object.method()
class Employe:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print(f"name is {self.name} and age is {self.age}")
        return 0
    @staticmethod
    def is_valid_position(position):
        valid_positions=["manager","casher","clerk"]
        return position in valid_positions
emlpoye1=Employe("ali",23)
print(emlpoye1.info())
print(Employe.is_valid_position("enginer"))
print(Employe.is_valid_position("manager"))