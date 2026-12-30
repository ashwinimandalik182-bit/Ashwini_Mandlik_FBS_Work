
class examination:
    def __init__(self, examId, subj, duration, totalMark, examDate):
        self.examId = examId
        self.subj = subj
        self.duration = duration
        self.totalMark = totalMark
        self.examDate = examDate

    # Getter and Setter for Exam ID
    def getExamId(self):
        return self.examId

    def setExamId(self, newExamId):
        self.examId = newExamId

    # Getter and Setter for Subject
    def getSubject(self):
        return self.subj

    def setSubject(self, newSubj):
        self.subj = newSubj

    # Getter and Setter for Duration
    def getDuration(self):
        return self.duration

    def setDuration(self, newDuration):
        self.duration = newDuration

    # Getter and Setter for Total Marks
    def getTotalMark(self):
        return self.totalMark

    def setTotalMark(self, newTotalMark):
        self.totalMark = newTotalMark

    # Getter and Setter for Exam Date
    def getExamDate(self):
        return self.examDate

    def setExamDate(self, newExamDate):
        self.examDate = newExamDate

    def display(self):
        print(f"Exam ID: {self.examId}, Subject: {self.subj}, Duration: {self.duration}, Total Marks: {self.totalMark}, Exam Date: {self.examDate}")


# Object Creation
e1 = examination(101, "Python", "3 Hours", 100, "15-11-2026")

# Getter
print(e1.getSubject())
print(e1.getTotalMark())
print("-----------------------before-------------------------------\n")
e1.display()
# Setter

e1.setSubject("Java")
e1.setTotalMark(80)
print("----------------------After Updating--------------------------\n")
# Display
e1.display()
