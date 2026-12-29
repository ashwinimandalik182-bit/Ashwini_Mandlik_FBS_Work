# 5. Find all of the words in a string that are less than 5 letters (take
# input from user)

# s= input("Enter the String:")
# a=s.split()
# for ch in a:
#     if len(ch)<5:
#         print(ch)
# print(a)

s= input("Enter the String:")
a=s.split()
ans = [ch for ch in a if len(ch)<5]
print(ans)