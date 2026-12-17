# 1. Create a class Book with members as bid,bname,price and author.Add following
# methods:
# a. Constructor (Support both parameterized and parameterless)
# b. Destructor
# c. ShowBook
class Book:
    def __init__(self, bid=0,bname="",price=0,author=""):
        self.bid=bid
        self.bname=bname
        self.price=price
        self.author=author
    def getBid(self):
        return self.bid
    def setBid(self,newBid):
        self.bid=newBid
    def getName(self):
        return self.bname
    def setName(self,newBname):
        self.bname=newBname
    def getPrice(self):
        return self.price
    def setPrice(self,newPrice):
        self.price=newPrice
    def getAuther(self):
        return self.auther
    def setAuther(self,newAname):
        self.auther=newAname
    def ShowBook(self):
        print(f"Book Id: {self.bid}")
        print(f"Book Name: {self.bname}")
        print(f"Book Price: {self.price}")
        print(f"Book Author: {self.author}")
    def __del__(self):
        print("Book object destroyed")

b=Book(1,"The Stranger",100,"xyz")
b.ShowBook()