n1=int(input("Enter the Number 1:"))
n2=int(input("Enter the Number 2:"))
try:

    print(n1//n2)
except ZeroDivisionError as z:# Specific Exception
    print("I am From Zero ",z)
except ValueError as v:
    print("I am From Value ",v)
except Exception as e:# Generalized Exception
    print(e)