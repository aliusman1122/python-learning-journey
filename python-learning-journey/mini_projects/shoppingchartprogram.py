print("___________ShoppingChartProgram___________")
foods=[]
prices=[]
total=0
while True:
    food=input("enter the name of food (q for quite): ")
    if food.lower()=="q":
        break
    else:
        price=float(input(f"enter the prices of {food}: $"))
        foods.append(food)
        prices.append(prices)
        total=total+price
print("___________YOUR CHART___________")
print("your ordered list is: ",",".join(foods))
"""for item in foods:
    print(item,end=",")"""
print(f"your total is : {round(total,2)}")
