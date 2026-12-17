
from movie import MovieTicket
from bus import Bus

class TicketManager:
    TicketDetail = {}

    def bookTicket(self):
        ticket = None

        tid = int(input("Enter Ticket ID:"))

        if tid in TicketManager.TicketDetail:
            print("Ticket ID already exists...")
            return

        cname = input("Enter Customer Name:")
        price = float(input("Enter Ticket Price:"))
        seat_no = input("Enter Seat Number:")

        print("1. Movie Ticket")
        print("2. Bus Ticket")

        ch = int(input("Enter Choice:"))

        if ch == 1:
            movie_name = input("Enter Movie Name:")

            ticket = MovieTicket(
                tid, price, seat_no, cname, movie_name
            )

        elif ch == 2:
            bus_name = input("Enter Bus Name:")

            ticket = Bus(
                tid, price, seat_no, cname, bus_name
            )

        else:
            print("Invalid Choice...")
            return

        TicketManager.TicketDetail[tid] = ticket

        print("Ticket Booked Successfully!")
