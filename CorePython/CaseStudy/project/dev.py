from emp import Emp
class Dev(Emp):
    def __init__(self,id,name,sal,bonus):
        super().__init__(id,name,sal)
        self.bonus=bonus
    # def getBonus(self):
    #     return self.bonus
    # def setBonus(self,Nbonus):
    #     self.bonus=Nbonus
    # def display(self):
    #     super().display()
    #     print(f"Bonus:{self.bonus}")
    # def calsal(self):
    #     print(f"Salary of HR:{self.sal+self.bonus}")

    def __str__(self):
            return super().__str__()+f'bonus={self.bonus}'
        
