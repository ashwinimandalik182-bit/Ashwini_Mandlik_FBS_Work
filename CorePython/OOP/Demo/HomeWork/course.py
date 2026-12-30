
class Course:
    def __init__(self, cId, cName, duration, fees, instructor, mode):
        self.cId = cId
        self.cName = cName
        self.duration = duration
        self.fees = fees
        self.instructor = instructor
        self.mode = mode

    # Getter and Setter for Course ID
    def getCourseId(self):
        return self.cId

    def setCourseId(self, newId):
        self.cId = newId

    # Getter and Setter for Course Name
    def getCourseName(self):
        return self.cName

    def setCourseName(self, newName):
        self.cName = newName

    # Getter and Setter for Duration
    def getDuration(self):
        return self.duration

    def setDuration(self, newDuration):
        self.duration = newDuration

    # Getter and Setter for Fees
    def getFees(self):
        return self.fees

    def setFees(self, newFees):
        self.fees = newFees

    # Getter and Setter for Instructor
    def getInstructor(self):
        return self.instructor

    def setInstructor(self, newInstructor):
        self.instructor = newInstructor

    # Getter and Setter for Mode
    def getMode(self):
        return self.mode

    def setMode(self, newMode):
        self.mode = newMode

    # Display Method
    def display(self):
        print(f"Course ID: {self.cId}, Course Name: {self.cName}, Duration: {self.duration}, Fees: {self.fees}, Instructor: {self.instructor}, Mode: {self.mode}")


# Object Creation
c1 = Course(101, "Python", "3 Months", 5000, "Rahul", "Online")

# Getter
print(c1.getCourseName())
print(c1.getFees())
print(c1.getMode())
c1.display()
# Setter
c1.setCourseName("Data Science")
c1.setFees(8000)
c1.setDuration("6 Months")
c1.setInstructor("Amit")
c1.setMode("Offline")

# Display Updated Details
c1.display()
