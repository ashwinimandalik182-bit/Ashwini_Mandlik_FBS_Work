# Q5. Write a Generator function to generate the multiplication table of a given number
def table(n):
    for i in range(1,11):
        yield n*i
n=int(input("Enter the Number:"))
ans=table(n)
for x in ans:
    print(x)
