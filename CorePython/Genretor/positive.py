# Create a generator that yields all positive numbers from a given list.
l=[-2,4,5,-3,9,-2,0,5,-1]
def positive():
    for i in l:
        if i>0:
            yield i
p=positive()
for n in p:
    print(n)
