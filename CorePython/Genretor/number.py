# Q1. Create a Generator function to generate numbers from 1 to 10 using yield.
def num():
    for i in range(1,11):
        yield i
res=num()
print(next(res))
print(next(res))
print(next(res))
print(next(res))
print(next(res))
print(next(res))
print(next(res))
print(next(res))
print(next(res))
print(next(res))
# print(next(res))