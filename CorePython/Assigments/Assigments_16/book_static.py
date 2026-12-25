# 1. Create a class Book with members as bid,bname,price and author.Add following
# methods:
# a. Constructor (Support both parameterized and parameterless)
# b. Destructor
# c. ShowBook
# d. Add static variable count and also maintain count of objects created.


class Book:
    count = 0

    def __init__(self, bid=0, bname="", price=0, author=""):
        self.bid = bid
        self.bname = bname
        self.price = price
        self.author = author

        Book.count += 1

    def getBid(self):
        return self.bid

    def setBid(self, newBid):
        self.bid = newBid

    def getName(self):
        return self.bname

    def setName(self, newBname):
        self.bname = newBname

    def getPrice(self):
        return self.price

    def setPrice(self, newPrice):
        self.price = newPrice

    def getAuthor(self):
        return self.author

    def setAuthor(self, newAname):
        self.author = newAname

    def ShowBook(self):
        print(f"Book Id: {self.bid}")
        print(f"Book Name: {self.bname}")
        print(f"Book Price: {self.price}")
        print(f"Book Author: {self.author}")

    @staticmethod
    def bookCount():
        print(f"Total Books Created: {Book.count}")

    def __del__(self):
        print("Book object destroyed")


b = Book(1, "The Stranger", 100, "XYZ")
b1 = Book(102, "Java", 600, "James")

b.ShowBook()
b1.ShowBook()

Book.bookCount()
