class Main:
    def login():
        uid=input("Enter the user id=")
        passw=input("Enter the Passwors=")
        if uid =="Admin" and passw=="1234":
            m=Main()
            m.showMenu()
        else:
            print("Invalid details")
def showMenu(self):

    em=EmpManage()
    while True:
        print("1.Add Emoloyee")
        print("2.Display Emoloyee")
        print("3.Search Emoloyee")
        print("4.Update Emoloyee")
        print("5.Delete Emoloyee")
        print("6.Exit..")
        choice=int(input("Enter Your choice:"))
        if choice==1:
            em.addEmp()
        elif choice==2:
            em.displayEmp()
        elif choice==3:
            em.searchEmp()
        elif choice==4:
            em.updateEmp()
        elif choice==5:
            em.deleteEmp()
        elif choice==6:
            print("ghar jao")
            break
        else:
            print("Invalid")