# Multiplication Table using yeild
def multi(n):
    for i in range(1,11):
        tb=n*i
        yield tb
n=int(input("Enter Number:"))  
num = multi(n)
for t in num:
    print(t)
