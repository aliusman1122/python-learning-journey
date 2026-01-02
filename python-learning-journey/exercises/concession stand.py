menu={"pizza":2.00,
      "popcorn":6.00,
      "lemonmart":2.00,
      "waterbottle":1.00,
      "frices":2.50,
      "gormet":2.00,
      "cake":4.00,
      "bubblegum":2.00,
      "crumbs":1.50,}
cart=[]
total =0
print("_ _ _ _ _ _ _ _ _ MENU _ _ _ _ _ _ _ _ _\n")
for key,value in menu.items():
    print(f"{key:10}: {value:.2f}$")
print("_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _")
while True:
    item=input("enter the item from menu or (q to quite): ").lower()
    if item=="q":
        break
    elif menu.get(item) is not None:
        cart.append(item)
print("_ _ _ _ _ _ _ _ _ Order _ _ _ _ _ _ _ _ _\n")
for item in cart:
    total+=menu.get(item)
    print(item,end=" ")
print()
print(f"your total is {total}$")