# Use a nested list comprehension to find all of the numbers from
# 1–1000 that are divisible by any single digit.

# a=[]
# for i in range(1,1001):
#     for j in range(1,i):
#         if i % j == 0:
#             a.append(i)
# print(a)

a = [i for i in range(1,1001) for j in range(1,10) if i % j==0]
print(a)