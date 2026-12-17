
from ticketMang import TicketManager


class Main:

    @staticmethod
    def login():

        cus_id = input("Enter Customer ID: ")
        passw = input("Enter Password: ")

        if cus_id == "admin" and passw == "12345":
            print("Login Successfully!!!")
            Main.selectType()

        else:
            print("Invalid Credentials!")


    @staticmethod
    def selectType():

        print("========Select Ticket Type========")
        print("M. Movie Ticket Booking")
        print("B. Bus Ticket Booking")

        ch = input("Enter Choice: ").upper()

        if ch == "M":
            Main.movieMenu()

        elif ch == "B":
            Main.busMenu()

        else:
            print("Invalid Choice!!!")


    @staticmethod
    def movieMenu():

        m = TicketManager()

        while True:

            print("=========Movie Ticket Booking=======")
            print("1. Book Ticket")
            print("2. Display All Tickets")
            print("3. Search Ticket")
            print("4. Update Ticket")
            print("5. Cancel Ticket")
            print("6. Calculate Discount")
            print("7. Exit")

            choice = int(input("Enter Choice: "))

            if choice == 1:
                m.bookTicket()

            elif choice == 2:
                m.displayTicket()

            elif choice == 3:
                m.searchTicket()

            elif choice == 4:
                m.updateTicket()

            elif choice == 5:
                m.cancelTicket()

            elif choice == 6:
                m.calDiscount()

            elif choice == 7:
                print("Thanks For the Booking!!")
                break

            else:
                print("Invalid Choice!")


    @staticmethod
    def busMenu():

        b = TicketManager()

        while True:

            print("=========Bus Ticket Booking=======")
            print("1. Book Ticket")
            print("2. Display All Tickets")
            print("3. Search Ticket")
            print("4. Update Ticket")
            print("5. Cancel Ticket")
            print("6. Calculate Discount")
            print("7. Exit")

            choice = int(input("Enter Choice: "))

            if choice == 1:
                b.bookTicket()

            elif choice == 2:
                b.displayTicket()

            elif choice == 3:
                b.searchTicket()

            elif choice == 4:
                b.updateTicket()

            elif choice == 5:
                b.cancelTicket()

            elif choice == 6:
                b.calDiscount()

            elif choice == 7:
                print("Thanks For the Booking!!")
                break

            else:
                print("Invalid Choice!")


Main.login()
