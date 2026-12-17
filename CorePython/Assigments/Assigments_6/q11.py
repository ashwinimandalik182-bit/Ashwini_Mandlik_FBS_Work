# 11. Check Armstrong number

def armstrong(n):
    org = n
    total = 0
    count = len(str(n))

    while n > 0:
        rem = n % 10
        total = total + rem**count
        n = n // 10

    if org == total:
        print("Armstrong Number")
    else:
        print("Not Armstrong Number")

n = int(input("Enter number: "))
armstrong(n)