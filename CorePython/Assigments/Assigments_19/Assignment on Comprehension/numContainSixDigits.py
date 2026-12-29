# 2. Find all of the numbers from 1–1000 that have a 6 in them
# for i in range(1,1001):
#     if i%10==6:
#         print(i)

num = [i for i in range(1,1000+1) if i % 10 ==6]
print(num)