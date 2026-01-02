#list comprehension = a concise way to create list in python
#                   compact and easier to read than taditional list
#         formula = [expression for value in iterable if condition]
#Exercise no: 01 (Simple List)
# double=[]
# for x in range(5):
#     double.append(x*2)
# print(double)
#Exercise no: 02
# double=[x*2 for x in range(11)]
#triple=[x*3 for x in range(21)]
# squr=[z*z for z in range(21)]
# print(squr)
#Exercise no: 03
# word=[char for char in "Hellow"]
# print(word)
# evennum=[x for x in range(21) if x%2==0]
# print(evennum)
#Exercise no: 04
# fruits=["orange","banana","apple","stobary"]
# fruits=[friut.upper() for friut in fruits]
# print(fruits)
#Exercise no: 05
# fruits=[friut.upper() for friut in ["orange","banana","apple","stobary"]]
# print(fruits)
#Exercise no: 06
# number=[-5,-4,-3,-2,-1,0,1,2,3,5,7,4,8,10,12]
# pos_num=[num for num in number if num>=0]
# neg_num=[num for num in number if num<0]
# even_num=[num for num in number if num%2==0]
# odd_num=[num for num in number if num%2==1]
# print(odd_num)
#Exercise no: 07
# grades =[10,20,30,45,50,65,70,78,98,87,76]
# grades=[grade for grade in grades if grade>60]
# print(grades)