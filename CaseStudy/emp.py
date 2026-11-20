from abc import ABC,abstractmethod
class Emp(ABC):
    def __init__(self,id,name,sal):
        self.id=id
        self.name=name
        self.sal=sal
    def getId(self):
        return self.id
    def setId(self,NewId):
        self.id=NewId
    
    def getName(self):
        return self.name
    def setName(self,NewName):
        self.name=NewName

    def getSal(self):
        return self.sal
    def setsal(self,NewSal):
        self.sal=NewSal

    def display(self):
        print(self.id,self.name,self.sal)
    @abstractmethod
    def calsal(self):
        pass

class Hr(Emp):
    def __init__(self,id,name,sal,com):
        super().__init__(id,name,sal)
        self.com=com
    def getcom(self):
        return self.com
    def setCom(self,Ncom):
        self.com=Ncom
    def display(self):
        super().display()
        print(f"Commision:{self.com}")
    def calsal(self):
        print(f"Salary of HR:{self.com+self.sal}")

class Dev(Emp):
    def __init__(self,id,name,sal,bonus):
        super().__init__(id,name,sal)
        self.bonus=bonus
    def getBonus(self):
        return self.bonus
    def setBonus(self,Nbonus):
        self.bonus=Nbonus
    def display(self):
        super().display()
        print(f"Bonus:{self.bonus}")
    def calsal(self):
        print(f"Salary of HR:{self.sal+self.bonus}")

e=Emp(1,"vaisha",30000)   
d=Dev(2,"Ashwini",40000,1000)   
h=Hr(5,"Sai",600000,2000) 
e.calsal()
d.calsal()
h.calsal()