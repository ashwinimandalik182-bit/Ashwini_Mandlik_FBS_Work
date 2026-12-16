import pickle 
class stud:
    def __init__(self,name,rno):
        self.name=name
        self.rno=rno
    def getName(self):
        return self.name
    def setName(self,newName):
        self.name=newName
    def getRno(self):
            return self.rno
    def setRno(self,newRno):
            self.name=newRno
    def display(self):
         print(f"Name:{self.name},Roll No:{self.rno}")
    def __str__(self):
         return f"Name:{self.name},Roll No:{self.rno}"
s1=stud("Ash",12)
s2=stud("Vaish",11)
s3=stud("Aaaru",12)
print(s1)

# f=open("abc.text","w+")
# f.write(str(s1))
# print(f.read())
# print("Success")
# f=open("demo.dat","wb+")
# pickle.dump(s2,f)
# pickle.dump(s1,f)


f=open("demo.dat","wb+")
d=pickle.load(f)
d.display()
d1=pickle.load(f)
d1.display()