from emp import Emp
class Hr(Emp):
    def __init__(self,id,name,sal,com):
        super().__init__(id,name,sal)
        self.com=com
    # def getcom(self):
    #     return self.com
    # def setCom(self,Ncom):
    #     self.com=Ncom
    # def display(self):
    #     super().display()
    #     print(f"Commision:{self.com}")

    def __str__(self):
        return super().__str__()+f'com={self.com}'
    