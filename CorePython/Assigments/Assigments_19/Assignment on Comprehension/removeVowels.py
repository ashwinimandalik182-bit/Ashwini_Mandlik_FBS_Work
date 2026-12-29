# 4. Remove all of the vowels in a string (take input from user)
# string=input("Enter String:")
# vowels="AEIOUaeiou"
# res=""
# for ch in string:
#     if ch not in vowels:
#         res+=ch
# print(res)

string=input("Enter String:")
vowels="AEIOUaeiou"
s=[ch for ch in string if ch not in vowels ]
print("".join(s))