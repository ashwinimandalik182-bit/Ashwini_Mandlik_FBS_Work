# # 1. Find all of the numbers from 1–1000 that are divisible by 8

# # Traditional Way

# for i in range(1,1001):
#     if i % 8==0:
#         print(i)
# print()


num = [ i for i in range(1,1000+1) if i % 8 ==0]
print(f"Number is Divided By 8:{num} ")