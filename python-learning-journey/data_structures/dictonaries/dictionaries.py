print("_____________Dictionaries_____________")
prices={"bag":"200$","books":"100$","uniform":"150$"}
#print(dir(prices))
#print(help(prices))
print(prices.get("books"))
#print(prices.pop("uniform"))
#prices.update({"shoes":"45$"})
#prices.update({"books":"10$"})
#keys=prices.keys()
#for key in keys:
#    print(key)
#values=prices.values()
#for value in values:
#    print(value)
#items=prices.items()
#for item in items:
#    print(item)
#if prices.get("books"):
#    print("item is here")
#else:
#    print("item is not here")
#price=prices.popitem()
#print(price)
#print(prices.clear())
items =prices.items()
for key,item in prices.items():
    print(f"{key}:{item}")