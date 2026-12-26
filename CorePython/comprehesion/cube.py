### This is the Traditional Way
l=[]
for i in range(1,11):
    l.append(i*i*i)
print(l)

## Compression
cube=[i*i*i for i in range(1,11)]
print("cube:",cube)