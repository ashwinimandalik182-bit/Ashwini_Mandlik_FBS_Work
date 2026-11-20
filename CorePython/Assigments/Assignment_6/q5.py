# 5. Sum of all prime numbers between 1 to n

def primeSum(n):
    total = 0
    for i in range(1, n+1):
        if i > 1:
            for j in range(2, i):
                if i % j == 0:
                    break
            else:
                total = total + i
    print(total)

n = int(input("Enter number: "))
primeSum(n)