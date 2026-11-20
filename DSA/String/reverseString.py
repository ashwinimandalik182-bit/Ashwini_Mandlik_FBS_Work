s="FirstBit Solution"
# #print(s[::-1])


# #2nd Approach
rev=""
# for i in range(len(s)-1,-1,-1):
#     rev=rev+s[i]
# print(rev)


# 3rd apppr
for ch in s:
    rev=ch+rev
print(rev)