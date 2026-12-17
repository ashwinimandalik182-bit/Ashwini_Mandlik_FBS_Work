# Create a class Product with members as pid,pname,price and quantity .Add
# following methods:
# d. Constructor (Support both parameterized and parameterless)
# e. Destructor
# # f. ShowBook

class Product:
    def __init__(self,pid=0,pname="",price=0,quantity=0):
        self.pid=pid
        self.pname=pname
        self.price=price
        self.quantity=quantity
    def getPid(self):
        return self.pid
    def setPid(self,newPid):
        self.pid=newPid
    def getPname(self):
       return self.pname
    def setPname(self,newPname):
        self.pname=newPname
    def getPrice(self):
           return self.price
    def setPrice(self,newPrice):
            self.price=newPrice
    def getQuan(self):
           return self.quantity
    def setQuan(self,newPrice):
            self.price=newPrice    
    def show(self):
         print(f"\n Product Id:{self.pid}")
         print(f"\n Product Name:{self.pname}")
         print(f"\n Product Price:{self.price}")
         print(f"\n Product Quantity:{self.quantity}")
    def __del__(self):
         print("Object Distroy")
p=Product(1,"Sunscreen",500,4)
p.show()
