
from ticket import Ticket

class Bus(Ticket):
    def __init__(self,t_id,price,seat_no,Cname,B_name):
     super().__init__(t_id,price,seat_no,Cname)
     self.B_name=B_name

    def getBusName(self):
        return self.B_name

    def setBusName(self,newB_name):
        self.B_name=newB_name

    def display(self):
        print(self)

    def __str__(self):
        return super().__str__() + f"\nBus Name:{self.B_name}"
