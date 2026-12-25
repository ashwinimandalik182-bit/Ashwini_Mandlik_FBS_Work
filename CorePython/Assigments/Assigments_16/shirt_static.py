# 3. Create a class Shirt with members as sid,sname,type(formal etc), price and
# size(small,large etc) .Add following methods:
# j. Constructor (Support both parameterized and parameterless)
# k. Destructor
# l. ShowBook
# m. For each size of shirt price should change by 10%.
# (eg. If 1000 is price then small price = 1000, medium = 1100,large=1200 and
# xlarge=1300) Use static concept.

class shirt:
    def __init__(self,sid=0,sname="",type="",price=0,size=0):
        self.sid=sid
        self.sname=sname
        self.type=type
        self.price=price
        self.size=size
    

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
