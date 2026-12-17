
from movie import MovieTicket
from bus import Bus


class TicketManager:

    TicketDetail = {}

    def bookTicket(self):

        if len(TicketManager.TicketDetail) == 0:
            tid = 1
        else:
            tid = max(TicketManager.TicketDetail.keys()) + 1

        print("Your Ticket ID is:", tid)

        cname = input("Enter Customer Name: ")

        seat_type = input(
            "Enter Seat Type (Premium/Standard/Sleeper): "
        ).lower()

        # Generate Seat Prefix

        if seat_type == "premium":
            prefix = "P"

        elif seat_type == "standard":
            prefix = "S"

        elif seat_type == "sleeper":
            prefix = "SL"

        else:
            print("Invalid Seat Type!")
            return

        # Generate Available Seat Number

        existing_seats = []

        for ticket in TicketManager.TicketDetail.values():

            if ticket.seat_type.lower() == seat_type:
                existing_seats.append(ticket.seat_no)

        seat_count = 101

        while prefix + str(seat_count) in existing_seats:
            seat_count += 1

        seat_no = prefix + str(seat_count)

        print("Your Generated Seat Number:", seat_no)

        date = input("Enter Date: ")
        time = input("Enter Time: ")

        print("1. Movie Ticket")
        print("2. Bus Ticket")

        ch = int(input("Enter Choice: "))

        if ch == 1:

            movie_name = input("Enter Movie Name: ")

            ticket = MovieTicket(
                tid, cname, seat_no, seat_type,
                date, time, movie_name
            )

        elif ch == 2:

            bus_no = input("Enter Bus Number: ")
            destination = input("Enter Destination: ")

            ticket = Bus(
                tid, cname, seat_no, seat_type,
                date, time, bus_no, destination
            )

        else:
            print("Invalid Choice!")
            return

        TicketManager.TicketDetail[tid] = ticket

        print("Ticket Booked Successfully!")


    def displayTicket(self):

        if len(TicketManager.TicketDetail) == 0:
            print("No Ticket Available")

        else:
            for ticket in TicketManager.TicketDetail.values():

                ticket.display()

                print("----------------------------------------")


    def searchTicket(self):

        tid = int(input("Enter Ticket ID: "))

        if tid in TicketManager.TicketDetail:

            ticket = TicketManager.TicketDetail[tid]

            print("Ticket Found Successfully!")

            ticket.display()

        else:
            print("Ticket Not Found!")


    def updateTicket(self):

        tid = int(input("Enter Ticket ID: "))

        if tid in TicketManager.TicketDetail:

            ticket = TicketManager.TicketDetail[tid]

            print("1. Update Customer Name")
            print("2. Update Seat Number")
            print("3. Update Seat Type")
            print("4. Update Date")
            print("5. Update Time")

            ch = int(input("Enter Choice: "))

            if ch == 1:

                name = input("Enter New Customer Name: ")
                ticket.setName(name)

                print("Name Updated Successfully!")

            elif ch == 2:

                seat = input("Enter New Seat Number: ")
                ticket.setSeatNo(seat)

                print("Seat Updated Successfully!")

            elif ch == 3:

                seat_type = input("Enter New Seat Type: ")
                ticket.setSeatType(seat_type)

                print("Seat Type Updated Successfully!")

            elif ch == 4:

                date = input("Enter New Date: ")
                ticket.setDate(date)

                print("Date Updated Successfully!")

            elif ch == 5:

                time = input("Enter New Time: ")
                ticket.setTime(time)

                print("Time Updated Successfully!")

            else:
                print("Invalid Choice!")

        else:
            print("Ticket Not Found!")


    def cancelTicket(self):

        tid = int(input("Enter Ticket ID: "))

        if tid in TicketManager.TicketDetail:

            del TicketManager.TicketDetail[tid]

            print("Ticket Cancelled Successfully!")

        else:
            print("Ticket Not Found!")


    def calDiscount(self):

        tid = int(input("Enter Ticket ID: "))

        if tid in TicketManager.TicketDetail:

            ticket = TicketManager.TicketDetail[tid]

            if not hasattr(ticket, "getPrice"):
                print("Price attribute is not available!")
                return

            price = ticket.getPrice()

            discount = price * 10 / 100

            final_price = price - discount

            print("Original Price:", price)
            print("Discount:", discount)
            print("Final Price:", final_price)

        else:
            print("Ticket Not Found!")
