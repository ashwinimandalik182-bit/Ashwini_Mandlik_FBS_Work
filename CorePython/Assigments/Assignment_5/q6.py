# 6. Write a program to print first n prime numbers.
n=10
for num in range(1,n):
        if num >1:
            for i in range(2,num):
                if num%i==0:
                    break
            else:
                    print(num)