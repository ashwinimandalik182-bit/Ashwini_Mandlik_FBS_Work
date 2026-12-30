def fb(n):
    a=0
    b=1
    for i in range(n):
        c=a+b
        yield a
        a=b
        b=c
for num in fb(50):
    print(num)
