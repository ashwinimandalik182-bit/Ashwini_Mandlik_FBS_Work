# Write a program to find sum of following series using functions :
# a. 1+ 2 + 3 + 4+..... + n
# b. 1!+ 2! + 3! + 4!+..... + n!
# c. 1^1 + 2^2 + 3^3+ ...... n^n
def sumSeries(n):
    sum=0
    for i in range(1,n+1):
        sum+=i
    print("Sum of Series=",sum)
def factSeires(n):
    total=0
    for i in range(1,n+1):
        fact=1
        for j in range(1,i+1):
            fact=fact*i
        total=total+fact
    print("Sum of Fact:",total)
def powerSum(n):
    total=0
    for i in range(1,n+1):
        total=total+i**i
    print("Sum of Power:",total)
n=int(input("Enter Numbers:"))

sumSeries(n)
factSeires(n)
powerSum(n)
