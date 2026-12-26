# # # def demo():
# # #     yiel


# # li=[]
# # for i in range(1,1000000):
# #     li.append(i)
# # print(li)

# def demo():
#     for i in range(1,11):
#         yield i
# d=demo()
# print(next(d))
# print(next(d))
# print(next(d))
# #next is the function which tske parameter as 
import sys
li=[i for i in range(1,100000)]
l2=(i for i in range(1,100000) )
print(sys.getsizeof(li))
print(sys.getsizeof(l2))