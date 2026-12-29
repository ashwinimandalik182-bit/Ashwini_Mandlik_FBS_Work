n1=int(input("Enter the Number 1:"))
n2=int(input("Enter the Number 2:"))
try:

    print(n1//n2)
except ZeroDivisionError as z:
    print("I am From Zero ",z)
except Exception as e:
    print(e)