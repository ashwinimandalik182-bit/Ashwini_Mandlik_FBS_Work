from abc import ABC, abstractmethod
class Vehicle:
    @abstractmethod
    def start(self):
        pass
class bike(Vehicle):
    def start(self):
        print("Bike Start with Button")
class car(Vehicle):
    def start(self):
        print("Car Start with Key")
b1=bike()
c1=car()
b1.start()
c1.start()