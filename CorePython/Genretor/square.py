# Q4. Create a Generator function to generate the square of numbers from 1 to 5.
def sqr():
    res=0
    for i in range(1,6):
        yield i*i
    #     res=i*i
    # return res
ans=sqr()
# print(next(ans))
# print(next(ans))
for x in ans:
    print(x)