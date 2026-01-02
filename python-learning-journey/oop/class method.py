# class method = allow oprator related to class itself
#             take(cls) as the first parameter, which represent the class itself
class Student:
    count = 0
    total_gpa=0
    def __init__(self,name,gpa):
        self.name=name
        self.gpa=gpa
        Student.count+=1
        Student.total_gpa+=gpa
# instance method
    def info(self):
        print(f"student name is {self.name} and his/her gpa is {self.gpa}.")
# class method
    @classmethod
    def getcount(cls):
        return f"total # of students: {cls.count}"
    @classmethod
    def avragegpa(cls):
        if Student.count==0:
            return 0
        else:
            return f"Average gpa is {cls.total_gpa/cls.count :.2f}"
student1=Student("ali",3.5)
student2=Student("ahmad",3.2)
student2=Student("asad",2.86)
print(Student.getcount())
print(Student.avragegpa())