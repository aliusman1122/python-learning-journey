#Exercise no:1 "1 line statement(ternary operator): X if condition else Y"
"""age=int(input("Enter your age: "))
vote="no you are not aligible to vote" if age<=18 else "please vote"
print(vote)"""

"""user_access =input("who is the user: ")
result = "Full access" if user_access=="admin" else "Limited access"
print(result)"""
#Exercise no:2 Valid user input 
# 1.username is no more than 12 character
# 2.username must not contain spaces
# 3.username must not digits
"""name = input(("Enter the Username: "))
if len(name)>12:
    print("username can't exceed by 12 characters")
elif not name.find(" ")==-1:
    print("username can not contain spaces")
elif not name.isalpha():
    print("username can not contain digits")

else:
    print(f"welcome {name}")"""
#Exercise no:3 indexing [start:end:step]
"""cnic="33403-0425593-0"
print(cnic[0:7:2])"""
name="sultan-mehmet-khan-hazratlr"
print(name[-5:])
