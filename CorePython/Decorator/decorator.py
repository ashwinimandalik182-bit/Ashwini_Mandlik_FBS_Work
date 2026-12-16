# def decorator(a):
#     print("I am in Decorator")

#     def wrapper(*ar):
#         print("Time started")
#         print("Before calling")
#         a(*ar)
#         print("Time stopped")
#         print("After calling")
#     return wrapper

# @decorator
# def auth():
#     print("Authentication is Done")

# auth()

# @decorator
# def sub(a,b):
#     print(a-b)

# sub(100,50)
# a=100
# b=88
# def demo(a,b):
#     if a>=b:
#         print(a)
#         demo(a-1,b)
#     return
# demo(a,b)

l=[1,2,3,4,5]
left=0
right=len(l)-1
while left<right:
   l[left],l[right]=l[right],l[left]
   left+=1
   right-=1

print(f"reversed list {l}")