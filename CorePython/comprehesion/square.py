### This is the Traditional Way

l1=[2,4,8,6,5]

print(l1)
l2=[]
for i in l1:
    l2.append(i**2)
print("Traditonal Way",l2)

## Compression

newlist=[a**2 for a in l1]
print("Newlist:",newlist)