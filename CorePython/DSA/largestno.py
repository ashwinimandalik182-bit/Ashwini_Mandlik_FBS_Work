
li = [1, 22, 3, 45, 222, 345, 33]

larg = li[0]
small = li[0]
secLar = float('-inf')
secSmall = float('inf')

for i in range(1, len(li)):
    if li[i] > larg:
        secLar = larg
        larg = li[i]
    elif li[i] > secLar and li[i] != larg:
        secLar = li[i]

    if li[i] < small:
        secSmall = small
        small = li[i]
    elif li[i] < secSmall and li[i] != small:
        secSmall = li[i]

print("Largest Element:", larg)
print("Smallest Element:", small)
print("Second Largest Element:", secLar)
print("Second Smallest Element:", secSmall)
