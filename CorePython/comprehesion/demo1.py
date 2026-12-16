# # l1=[2,4,8,6,5]
# # l2=[a**2 for a in l1]
# # print(l2)
# # # for i in l1:
# # #     l2.append(i**2)
# # # print(l2)


# # l1=[3,4,5,1,2]
# # print(l1)
# # l2=[]
# # for a in l1:
# #     l2.append(a+20)
# # print(l2)

# # l1=[3,4,5,1,2]
# # print(l1)
# # l2=[a+20 for a in l1]
# # print(l2)
# # li=[]
# # for i in range(1,11):
# #     # print(i**3)
# #     li.append(i**3)
# # print(li)

# # newlist=[i**3 for i in range(1,11)]
# # print(newlist)

# li=[1,2,3,4,5,6,7,8,9]
# # l2=[]
# # for i in li:
# #     if (i%2!=0):
# #         l2.append(i**2)
# # print(l2)

# # newlist=[i**2 for i in li if i%2!=0]
# # print(newlist)


# # #set comprehension
# # s="i am good in coding"
# # new={i for i in s if i in 'AEIOUaeiou'}
# # print(new)

# l=[1,2,3,4,5,6,7,8,9]
# # n=[]
# # for i in li:
# #     if i%2==0:
# #         n.append("Even")
# #     else:
# #         n.append("Odd")
# # print(n)

# n=['Even' if i%2==0 else "Odd" for i in li]
# print(n)

# d={}
# for i in range(11,26):
#     d[i]=i*i
# print(d)


# d={i:i*i for i in range(11,26)}
# print(d)

d={i:i*i for i in range(11,26) if i%2!=0}
print(f'odd number square between 11 to 26 in dictionary format {d}')