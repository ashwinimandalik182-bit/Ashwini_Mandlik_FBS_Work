
from ticket import Ticket

class MovieTicket(Ticket):
    def __init__(self,t_id,price,seat_no,Cname,movie_name):
        super().__init__(t_id,price,seat_no,Cname)
        self.movie=movie_name

    def getMovieName(self):
        return self.movie

    def setMovieName(self,newMovieName):
        self.movie=newMovieName

    def display(self):
        print(self)

    def __str__(self):
        return f"Ticket Id:{self.t_id}\nTicket Price:{self.price}\nMovie:{self.movie}"
