class bankAcc:
    def __init__(self,accNo,hName,balance,branch,accType):
        self.accNo=accNo
        self.hName=hName
        self.balance=balance
        self.branch=branch
        self.accType=accType
        
    def getAccNo(self):
        return self.accNo
    def setnewAccNo(self,newAccno):
        self.accNo=newAccno

    def getAccHname(self):
        return self.hName
    def setnewAccHname(self,newAccHname):
        self.hName=newAccHname

    def getAccBal(self):
            return self.balance
    def setnewAccBal(self,newAccBal):
            self.balance=newAccBal

    def getAccBranch(self):
        return self.branch
    def setnewAccBranch(self,newAccBranch):
        self.branch=newAccBranch

    def display(self):
        print(f"Account No : {self.accNo}, Account Holder Name : {self.hName}, Balance : {self.balance}, Branch : {self.branch}, Account Type : {self.accType}")

b1=bankAcc(2356778,"mrs. Bhide",7389200,"Pune","Saving")
#b1.display()
print(b1.getAccHname(),b1.getAccBal())

#change Acc Holder Name
b1.setnewAccHname("sakshi")

#Change ACc Balacne
b1.setnewAccBal(9999999)
#Chang Acc no
b1.setnewAccNo(123456789)
#Change Branch
b1.setnewAccBranch("Mumbai")

print("Account Name:",b1.getAccHname(), "Acc Holder Name:",b1.getAccHname,"Acc Balance :",b1.getAccBal,"branch :",b1.getAccBranch)
b1.display()