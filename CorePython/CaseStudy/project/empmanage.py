from hr import Hr
from dev import Dev
class EmpManage:
    empdetails={}
    def addEmp(self):

        emp=None

        eid=int(input("Enter Id of employee:"))

        if eid in EmpManage.empdetails:

            print("Employee id already exist..")
        else:

            name=input("Enter name of employee:")

            sal=float(input("Enter salary of employee:"))

            ch=int(input("1.For HR 2. For Dev:"))
            
            if ch==1:

                com=float(input("Enter Commission for HR:"))
                emp=Hr(eid,name,sal,com)
            elif ch==2:
                bonus=float(input("Enter Bonus for Dev:"))
                emp=Dev(eid,name,sal,bonus)
            else:
                print("Invalid input..")
            EmpManage.empdetails[eid]=emp
            print("Employee added successfully")

    def displayEmp(self):
        if not  EmpManage.empdetails:
            print("Employee Not Exist")
        else:
            for k,v in EmpManage.empdetails.items():
                print(f"{k}:{v}")
       # print(EmpManage.empdetails)
    def searchEmp(self):
        eid=int(input("Enter The ID of employee:"))
        if eid in EmpManage.empdetails:
            print(EmpManage.empdetails[eid])
        else:
            print("Emolyee with this id not found")
        #print("Iam in search employee")
    def updateEmp(self):
        eid=int(input("Enter the ID of Employee"))
        if eid in EmpManage.empdetails:
            newName=input("Enter the Updated Name of Employee:")
            EmpManage.empdetails[eid].setName(newName)
            print("Name Updated Successfully")
        #print("Iam in update employee")
    def deleteEmp(self):
        eid=int(input("Enter the ID of Employee"))
        if eid in EmpManage.empdetails:
            print(f"Employee with {eid}")
            
       # print("Iam in delete employee")
    
