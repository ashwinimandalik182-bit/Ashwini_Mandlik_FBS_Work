
from abc import ABC, abstractmethod

class Ticket(ABC):
    def __init__(self,t_id,price,seat_no,Cname):
        self.t_id=t_id
        self.name=Cname
        self.price=price
        self.seat_no=seat_no

    @abstractmethod
    def display(self):
        pass

    def getPrice(self):
        return self.price

    def setPrice(self,newPrice):
        self.price=newPrice

    def getName(self):
        return self.name

    def setName(self,newCName):
        self.name=newCName

    def getSeat_no(self):
        return self.seat_no

    def setSeat_no(self,newSeat_no):
        self.seat_no=newSeat_no

    def __str__(self):
        return f"Ticket ID:{self.t_id}\nCustomer Name:{self.name}\nPrice:{self.price}\nSeat No:{self.seat_no}"
