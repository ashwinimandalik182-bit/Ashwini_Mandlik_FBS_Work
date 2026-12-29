# 3. Count the number of spaces in a string (take input from user)

# Traditional Way

sen=input("Enter the Sentence:")
# c=0
# for ch in sen:
#     if ch==" ":
#         c+=1
# print(f"Count the Spaces:{c}")

sen=[ch for ch in sen if ch==" " ]
print(sen)
print(len(sen))
