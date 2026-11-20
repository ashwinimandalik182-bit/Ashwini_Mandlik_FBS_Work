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
