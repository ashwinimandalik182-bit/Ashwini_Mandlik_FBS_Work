
from ticket import Ticket

class Bus(Ticket):
    def __init__(self,t_id,Cname,seat_no,seat_type,
                     Date,time,BusNo,Destination):
     super().__init__(t_id,Cname,seat_no,seat_type,
                     Date,time)
     self.BusNo=BusNo
     self.Destination=Destination

    def getBusNum(self):
        return self.BusNo
    def setBusNum(self,newBusNo):
        self.BusNo=newBusNo

    def getDesti(self):
        return self.Destination
    def setDesti(self,newDesti):
        self.Destination=newDesti
    def display(self):
        print(self)

    def __str__(self):
        return (super().__str__() + f"\nBus Number:{self.BusNo}"
                                    +f"\nDestination:{self.Destination}")
    
