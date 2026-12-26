#Traditional Way
d={}
for i in range(11,26):
    d[i]=i*i
print("Dictonary 1:",d)

# Compression 
dic={i:i*i for i in range(1,26) if i%2!=0}
print("Dictonary:",dic)