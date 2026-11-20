# 7. Write a program to find sum of digits of a number.
def digitSum(n):
    total=0
    while n>0:
        rem=n%10
        total=total+rem
        n=n//10
    print("Sum",total)
n=int(input("Enter the Number:"))
digitSum(n)
