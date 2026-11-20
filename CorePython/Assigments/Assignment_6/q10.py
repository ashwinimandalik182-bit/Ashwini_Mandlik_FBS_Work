# 10. Check whether year is leap year or not

def leapYear(y):
    if y % 400 == 0:
        print("Leap Year")
    elif y % 100 == 0:
        print("Not Leap Year")
    elif y % 4 == 0:
        print("Leap Year")
    else:
        print("Not Leap Year")

y = int(input("Enter Year: "))
leapYear(y)