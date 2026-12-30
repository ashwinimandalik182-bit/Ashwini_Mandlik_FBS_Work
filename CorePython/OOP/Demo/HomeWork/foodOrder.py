
class foodOrder:
    def __init__(self, oId, cName, amt, addr, oStatus):
        self.oId = oId
        self.cName = cName
        self.amt = amt
        self.addr = addr
        self.oStatus = oStatus

    # Getter and Setter for Order ID
    def getOrderId(self):
        return self.oId

    def setOrderId(self, newId):
        self.oId = newId

    # Getter and Setter for Customer Name
    def getCustomerName(self):
        return self.cName

    def setCustomerName(self, newName):
        self.cName = newName

    # Getter and Setter for Amount
    def getAmount(self):
        return self.amt

    def setAmount(self, newAmount):
        self.amt = newAmount

    # Getter and Setter for Address
    def getAddress(self):
        return self.addr

    def setAddress(self, newAddress):
        self.addr = newAddress

    # Getter and Setter for Order Status
    def getOrderStatus(self):
        return self.oStatus

    def setOrderStatus(self, newStatus):
        self.oStatus = newStatus

    def display(self):
        print(f"Order ID = {self.oId}, Customer Name = {self.cName}, Amount = {self.amt}, Address = {self.addr}, Order Status = {self.oStatus}")


# Object Creation
f1 = foodOrder(101, "Ashwini", 500, "Pune", "Pending")

# Getting Values
print(f1.getCustomerName())
print(f1.getAmount())
print(f1.getOrderStatus())

# Updating Values
f1.setCustomerName("Sakshi")
f1.setAmount(800)
f1.setAddress("Mumbai")
f1.setOrderStatus("Delivered")

# Display Updated Details
f1.display()
