
class Product:
    discount = 10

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

    def setQuan(self,newQuan):
        self.quantity=newQuan

    def show(self):
        print(f"\nProduct Id: {self.pid}")
        print(f"Product Name: {self.pname}")
        print(f"Product Price: {self.price}")
        print(f"Product Quantity: {self.quantity}")

    def showDiscount(self):
        dis = self.price * Product.discount / 100
        self.price = self.price - dis
        print(f"Discount Applied: {dis}")
        print(f"Final Price: {self.price}")

    def __del__(self):
        print("Object Destroyed")


p=Product(1,"Sunscreen",500,4)

p.show()
p.showDiscount()
