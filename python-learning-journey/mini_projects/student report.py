Name = input("Enter Student name: \n")
sub_mark={}
for i in  range(5):
    subject = input(f"Enter subject {i+1}: ")
    marks =int(input(f"Enter the marks for {subject}:  "))
    sub_mark[subject]=marks
total = sum(sub_mark.values())
percentage = (total/500)*100
if percentage >=80:
    Grade = "A"
elif percentage >=60:
    Grade ="B"
elif percentage >=40:
    Grade = "C"
else:
    Grade="Fail"
print("---------------------STUDENT REPORT------------------------")
print("Name: ",Name)
print("sub_mark: ",sub_mark)
print(f"total: {total}")
print(f"percentage: {percentage}")
print("Grade: ",Grade)


    
    