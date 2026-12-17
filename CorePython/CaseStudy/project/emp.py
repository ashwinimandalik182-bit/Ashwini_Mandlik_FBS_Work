class Emp():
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

    def __str__(self):
            return f'id={self.id} name={self.name} sal={self.sal}'
        
    
# class Hr(Emp):
#     def __init__(self,id,name,sal,com):
#         super().__init__(id,name,sal)
#         self.com=com
#     def getcom(self):
#         return self.com
#     def setCom(self,Ncom):
#         self.com=Ncom
#     def display(self):
#         super().display()
#         print(f"Commision:{self.com}")
    
# class Dev(Emp):
#     def __init__(self,id,name,sal,bonus):
#         super().__init__(id,name,sal)
#         self.bonus=bonus
#     def getBonus(self):
#         return self.bonus
#     def setBonus(self,Nbonus):
#         self.bonus=Nbonus
#     def display(self):
#         super().display()
#         print(f"Bonus:{self.bonus}")
    