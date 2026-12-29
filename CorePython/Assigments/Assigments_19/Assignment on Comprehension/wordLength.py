# 6. Use a dictionary comprehension to count the length of each word
# in a sentence (take input from user)

# d={}
# string=input("Enter String:")
# s=string.split()
# for  ch in s:
#     d[ch]=len(ch)
# print(d)

string=input("Enter String:")
s=string.split()
d={ch:len(ch) for ch in s}
print(d)