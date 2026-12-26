# def demo():
#     yield
def demo():
    for i in range(1,11):
         yield i
d=demo()
print(next(d))
print(next(d))
print(next(d))
print(next(d))
print(next(d))
