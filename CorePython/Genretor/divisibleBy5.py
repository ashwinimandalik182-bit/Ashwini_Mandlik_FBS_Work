# Create a generator that yields numbers divisible by 5 between 1 and 100.
def Divide():
    for i in range(1,101):
        if i % 5==0:
            yield i
d=Divide()
for num in d:
    print(num)