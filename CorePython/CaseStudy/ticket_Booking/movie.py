
from ticket import Ticket

class MovieTicket(Ticket):

    def __init__(self,t_id,Cname,seat_no,seat_type,
                 Date,time,movie_name):

        super().__init__(t_id,Cname,seat_no,seat_type,
                 Date,time)

        self.movie = movie_name
    

    def getMovieName(self):
        return self.movie

    def setMovieName(self, newMovieName):
        self.movie = newMovieName

    def display(self):
        print(self)

    def __str__(self):
        return (super().__str__() +
                f"\nMovie Name: {self.movie}" +
                f"\nShow Date: {self.Date}" +
                f"\nShow Time: {self.time}")
