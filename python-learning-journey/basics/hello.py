#Exercise no: 01
# print("value of __name__ is :",__name__)
#Exercise no: 02
#import test
def greet(name):
    #print(f"hello {name}")
    return f"hello {name}!"
print("this line run no matter whats....")
if __name__=="__main__":
    print("only when the file runs")
    print(greet("ali"))
