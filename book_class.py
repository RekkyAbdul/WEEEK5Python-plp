# This PROGRAM implement OBject Oriented Programming principle
# Class Inheritance, Encapsulation ans Polymorphism
# Object:BOOK
class Book:   #parent class
    def __init__(self,title,author,price): #initialize instance attributes for every object
        self.title = title
        self.author = author
        self.price = price

## Encasulating attributes and functions
    def get_price(self):
        return self.price
    
    def set_price(self, new_price):
        if new_price > 0:
            self.price = new_price
        else: 
            print("enter positive price")

    def get_detials(self):
        return f"book: {self.title} By {self.author}, price: $ {self.price}"

# Subclass Inheritance
class Ebook(Book):
    def __init__(self, title, author, price, filesize):
        super().__init__(title, author, price)
        self.filesize = filesize
    def get_detials(self):    #polymorphism overwriting get_details in main class
        return  f"Ebook: {self.title} By {self.author},|Size:{self.filesize}MB |price: ${self.price}"

class AudioBook(Book):
     def __init__(self, title, author, price, length):
        super().__init__(title, author, price)
        self.length = length
     def get_detials(self):    #polymorphism overwriting get_details in main class
        return f"AudioBook: {self.title} By {self.author},|length:{self.length} |price: ${self.price}"

# create new object of main class
ebook1 = Ebook("Disciplibe","France Mike",78,2.5)
audiobook1 = AudioBook("Mastering Storytelling", "Abdullahi R.",40,3)
book1 = Book("fancy","M.K Joe",50)

book1.set_price(20) #polymorghism: change price of book class without affecting subclass prices

# output the data in all subclasses
Books = [book1,ebook1,audiobook1]
for x in Books:
    print(x.get_detials())
