class student:
    def __init__(self,rno, name, cgpa):
        self.rno=rno
        self.name=name
        self.cgpa=cgpa

    def getRno(self):
        return self.rno
    def setnewRno(self,newRno):
        self.rno=newRno

    def getName(self):
        return self.name
    def setnewName(self,newName):
        self.name=newName

    def getCgpa(self):
            return self.cgpa
    def setnewCgpa(self,newCgpa):
            self.name=newCgpa

    def display(self):
        print(f"Roll No : {self.rno}, Name : {self.name}, CGPA : {self.cgpa}")

s1=student(1,"kartik",8.3)
s2=student(2,"Ashwini",7.5)
s1.display()
print(s1.getCgpa())
#print(s1.name)
print(s2.getCgpa())