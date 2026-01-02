#magic_methods = dunder (double underscore) ther use the some build in methods
class Book:
    def __init__(self,title,author,num_pages):
        self.title=title
        self.author=author
        self.num_pages=num_pages
    def __str__(self):
        return f"title of book is '{self.title}' and author is '{self.author}'"
    def __eq__(self, other):
        return self.title==other.title and self.author==other.author
    def __lt__(self,other):
        return self.num_pages<other.num_pages
    def __gt__(self,other):
        return self.num_pages>other.num_pages
    def __add__(self,other):
        return self.num_pages+other.num_pages
    def __contains__(self,keyword):
        return keyword in self.title or keyword in self.author
    def __getitem__(self,key):
        if key=="title":
            return self.title
        elif key =="author":
            return self.author
        elif key=="num_pages":
            return self.num_pages
book1=Book("we are born as a leader","ahmad raza",234)
book2=Book("seven habits of leader","stieve john",325)
book3=Book("stories of prophets","ali ahmad",500)
print("***********")
print("***********")
print(book1)
print("***********")
print(book1==book2)
print("***********")
print(book2<book3)
print("***********")
print(book3>book1)
print("***********")
print(book1+book2)
print("***********")
print("lion" in book2)
print("***********")
print(book1["title"])
print(book1["author"])
print(book1["num_pages"])
print("***********")
print("***********")