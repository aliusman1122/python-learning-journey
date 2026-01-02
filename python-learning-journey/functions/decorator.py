#Decorators
def add_sprinkle(func):
    def wrapper():
        print("you add the sprinkles🥖")
        func()
    return wrapper
def add_stobary(func):
    def wrapper():
        print("you add the stoberry 🍓")
        func()
    return wrapper

@add_sprinkle
@add_stobary
def ice_cream():
    print("here is your ice_cream 🍨")
ice_cream()
    