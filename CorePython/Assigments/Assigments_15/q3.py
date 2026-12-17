# 3. Create a class Shirt with members as sid,sname,type(formal etc), price and
# size(small,large etc) .Add following methods:
# g. Constructor (Support both parameterized and parameterless)
# h. Destructor
# i. ShowBook
class shirt:
    def __init__(self,sid=0,sname="",type="",price=0,size=0):
        self.sid=sid
        self.sname=sname
        self.type=type
        self.price=price
        self.size=size
    def getSid(self):
        return self.sid
    def setSid(self,newSid):
        self.sid=newSid
    def getSname(self):
            return self.sname
    def setSname(self,newSname):
            self.sid=newSname
    def getType(self):
            return self.sid
    def setType(self,newType):
            self.sid=newType
    def getPrice(self):
            return self.price
    def setPrice(self,newPrice):
            self.sid=newPrice
    def getSize(self):
                return self.size
    def setSize(self,newSize):
                self.size=newSize

    def __del__(self):
          print("Destroy")
    def show(self):
          print(f"Shirt Id:{self.sid}")
          print(f"Shirt Name:{self.sname}")
          print(f"Shirt Type:{self.type}")
          print(f"Shirt Price:{self.price}")
          print(f"Shirt Size:{self.size}")
s1=shirt(1,"T-Shirt","Casual",800,35)
s2=shirt(2,"Shirt","Formal",1200,45)
s1.show()
s2.show()
