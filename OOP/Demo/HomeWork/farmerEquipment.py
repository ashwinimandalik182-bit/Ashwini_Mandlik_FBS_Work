
class farmEquipment:
    def __init__(self, eId, name, price, brand, power):
        self.eId = eId
        self.name = name
        self.price = price
        self.brand = brand
        self.power = power

    # Getter and Setter for Equipment ID
    def getEid(self):
        return self.eId

    def setEid(self, newEid):
        self.eId = newEid

    # Getter and Setter for Name
    def getName(self):
        return self.name

    def setName(self, newName):
        self.name = newName

    # Getter and Setter for Price
    def getPrice(self):
        return self.price

    def setPrice(self, newPrice):
        self.price = newPrice

    # Getter and Setter for Brand
    def getBrand(self):
        return self.brand

    def setBrand(self, newBrand):
        self.brand = newBrand

    # Getter and Setter for Power
    def getPower(self):
        return self.power

    def setPower(self, newPower):
        self.power = newPower

    def display(self):
        print(f"Equipment ID: {self.eId}, Name: {self.name}, Price: {self.price}, Brand: {self.brand}, Power: {self.power}")


# Object Create
f1 = farmEquipment(101, "Tractor", 800000, "Mahindra", "50 HP")

# Getter
print(f1.getName())
print(f1.getPrice())

# Setter
f1.setName("Rotavator")
f1.setPrice(150000)
f1.setBrand("John Deere")
f1.setPower("45 HP")

# Display Updated Details
f1.display()
