#class variable = Shared  among all instance of class
                # defined outside the cinstructor || instance variable defines inside the constructor
                # allaow you to shared data among  all objects created from that class
#Exercise no: 01
# class Student:
#     def __init__(self,name,age):
#         self.name=name      #instance variable
#         self.age=age
# student1=Student("ali",20)
# print(student1.name)
# print(student1.age) 

#Exercise no: 02
class Student:
    class_year=2026
    num_student=0
    def __init__(self,name,age):
        self.name=name
        self.age=age
        Student.num_student+=1
student1=Student("osamn",22)
student2=Student("ali",21)
student3=Student("ahmad",25)
# print(Student.num_student)
# print(student1.name)
# print(student1.age)
print(Student.class_year)#its a best practice to call the class variable through the class name not with a object
print("****************************************************")
print(f"you passing year is {Student.class_year} and class members are {Student.num_student}.")
print(student1.name)
print(student2.name)
print(student3.name)
print("****************************************************")