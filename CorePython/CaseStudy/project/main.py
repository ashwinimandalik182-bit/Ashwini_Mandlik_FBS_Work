from empmanage import EmpManage
class Main:
    def login():
        uid=(input("Emter user id:"))
        passw=(input("Enter password:"))

        if uid=="admin" and passw=="1234":
            m=Main
            m.showMenu()

        else:
            print("Invalid details..")

    def showMenu():
        em=EmpManage()
        while True:
            print("1.Add Employee")
            print("2.Display Employee")
            print("3.Search Employee")
            print("4.Update Employee")
            print("5.Delete Employee")
            print("6.Exit...")
            cho=int(input("Enter choice:"))
            if cho==1:
                em.addEmp()
            elif cho==2:
                em.displayEmp()
            elif cho==3:
                em.searchEmp()
            elif cho==4:
                em.updateEmp()
            elif cho==5:
                em.deleteEmp()
            elif cho==6:
                print("Thankuuu...")
                break
            else:
                print("Invalid details..")
Main.login()
