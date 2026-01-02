#___________2D collection(2D lsit,tuple,set)_____________
#Exercise no: 01
"""glociries =[]
fruit=["banana","apple","mango"]
vegetable=["potato","onion","cocamber"]
dryfruit=["pinat","elmonnd","pista"]
glociries=[fruit,vegetable,dryfruit ] #all are seperated by list within the list
#glociries=fruit+vegetable+dryfruit #all items are in single line seperated by comma
for items in glociries:
    print(items)
print("_________________")
#print(glociries[2][0])
#print(glociries[0].index("banana"))
for i,category in enumerate(glociries):
    if "pista" in category:
        print("found at list",i,"index",category.index("pista"))
        """
#Exercise no: 02        
"""clothes={} #as the written,we can save any of collection within other collection
officedress={"pent","short","tie","coat"}
traditionaldress=["shalvar","kurta","pagh","romal"]
clothes=officedress,traditionaldress
for items in clothes:
    print(items,end="")
print()"""
#Exercise no: 03
print("___________keypad__________")
keypad=((1,2,3),
        (4,5,6),
        (7,8,9),
        ("*",0,"#"))
for row in keypad:
    for num in row:
        print(num,end=" ")
    print()