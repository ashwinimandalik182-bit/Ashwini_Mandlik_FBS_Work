
from ticketMang import TicketManager

class Main:

    @staticmethod
    def login():
        cus_id = input("Enter Customer ID:")
        passw = input("Enter Password:")

        if cus_id == "admin" and passw == "12345":
            print("Login Successfully!!!")
            Main.showMenu()
        else:
            print("Invalid Credentials!")

    @staticmethod
    def showMenu():
        cs = TicketManager()

        while True:
            print("\n===== TICKET BOOKING SYSTEM =====")
            print("1. Book Ticket")
            print("2. Display All Tickets")
            print("3. Search Ticket")
            print("4. Update Ticket")
            print("5. Cancel Ticket")
            print("6. Calculate Discount")
            print("7. Exit")

            choice = int(input("Enter Choice:"))

            if choice == 1:
                cs.bookTicket()

            elif choice == 2:
                cs.displayTicket()

            elif choice == 3:
                cs.searchTicket()

            elif choice == 4:
                cs.updateTicket()

            elif choice == 5:
                cs.cancelTicket()

            elif choice == 6:
                cs.calDiscount()

            elif choice == 7:
                print("Thank You!")
                break

            else:
                print("Invalid Choice!")

Main.login()
