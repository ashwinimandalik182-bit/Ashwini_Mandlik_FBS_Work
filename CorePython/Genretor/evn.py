# Q2. Write a Generator function to generate even numbers from 1 to 20.
def evn():
    for i in range(1,21):
        if i%2==0:
            yield i
        else:
            continue
def odd():
    for i in range(1,21):
        if i%2!=0:
            yield i
        else:
            continue
o=odd()
print("Odd Numbers")
for y in o:
    print(y)


n=evn()
print("Even Numbers")
for x in n:
    print(x)

# print(next(n))
# print(next(n))
# print(next(n))
# print(next(n))
# print(next(n))
# print(next(n))
# print(next(n))
# print(next(n))
# print(next(n))
# print(next(n))