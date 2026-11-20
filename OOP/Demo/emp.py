from abc import ABC,abstractmethod
class emp(ABC):
    def __init__(self,id,name,sal):
        self.id=id
        self.name=name
        self.sal=sal
    def display(self):
        print(f"ID={self.id}, Name={self.name}, Salary={self.sal}")

    def getId(self):
        return self.rollno
    def setId(self,newId):
        self.id=newId

    def getId(self):
            return self.name
    def setId(self,newName):
            self.name=newName

    def getId(self):
            return self.sal
    def setId(self,newSal):
            self.sal=newSal

e1=emp(12,'sakshi',12345)
e1.display()