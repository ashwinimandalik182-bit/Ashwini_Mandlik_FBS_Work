from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class cat(Animal):
    def sound(self):
        print("Cat Meow")
class dog(Animal):
    def sound(self):
        print("Dog Bark")

c1=cat()
d1=dog()
c1.sound()
d1.sound()