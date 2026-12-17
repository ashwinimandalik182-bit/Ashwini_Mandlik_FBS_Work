
from abc import ABC, abstractmethod

class Ticket(ABC):
    def __init__(self,t_id,Cname,seat_no,seat_type,Date,time):
        self.t_id=t_id
        self.Cname=Cname
        self.seat_no=seat_no
        self.seat_type=seat_type
        self.Date=Date
        self.time=time
        
    @abstractmethod
    def display(self):
        pass

    def gettId(self):
        return self.t_id
    def gettId(self,newTid):
        self.t_id = newTid
    def getName(self):
            return self.Cname
    def setName(self,newCName):
            self.name=newCName
    def getSeatNo(self):
        return self.seat_no
    def setSeatNo(self,newSeatNo):
        self.seat_no=newSeatNo
    def getSeatType(self):
         return self.seat_type
    def setSeatType(self,NewseatT):
        self.seat_type=NewseatT
    def getDate(self):
        return self.Date
    def setSeat_no(self,newDate):
        self.Date=newDate
    def getTime(self):
        return self.Date
    def setTime(self,newTime):
        self.Date=newTime

    def __str__(self):
        return f"Ticket ID:{self.t_id}\nCustomer Name:{self.Cname}\nSeat No:{self.seat_no}\nDate:{self.Date}\nTime:{self.time}"
