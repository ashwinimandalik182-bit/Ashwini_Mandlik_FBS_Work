class Student:
    studenCount=0
    def __init__(self, frn, name, batch):
        self.frn = frn
        self.name = name
        self.batch = batch
    
        Student.studenCount+=1
    def getFRN(self):
        return self.frn

    def setFRN(self, nfrn):
        self.frn = nfrn

    def getName(self):
        return self.name

    def setName(self, nName):
        self.name = nName

    def getBatch(self):
        return self.batch

    def setBatch(self, nBatch):
        self.batch = nBatch

    # def getIName(self):
    #     return self.iName

    # def setIName(self, nIName):
    #     self.iName = nIName

    def display(self):
        print(f"FRN={self.frn} Name={self.name} Batch={self.batch} ")



class PlacedStudent(Student):

    def __init__(self, frn, name, batch, companyName):
        super().__init__(frn, name,batch)

        
       
        self.companyName = companyName
        #self.city = city

    def getCompanyName(self):
        return self.companyName

    def setCompanyName(self, nCompany):
        self.companyName = nCompany

    # def getCity(self):
    #     return self.city

    # def setCity(self, nCity):
       #self.city = nCity

    def displayPlacement(self):
        super().display()
        print(f"Company={self.companyName}")
        print(super().studenCount)



#print("Placed Student Details")

ps1 = PlacedStudent(15, "Ashwini", "Sep Python", "TCS")
s1=Student(2,"Vaishnvi","Sep Data Analytics")
ps1.displayPlacement()
s1.display()
# ps1=displayPlacement()