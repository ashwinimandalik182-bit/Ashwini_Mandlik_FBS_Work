# 1 Understand  that Your Fucntion is  object of Function classs
# a=10
# print(type(a))
# def demo():
#     print("I am In Demo")
# print(type(demo))

# 2. We can Stored the function in VAriable 
# def demo():
#     print("I am in Demo")
# x=demo
# x()

# 3 We can Pass the function as arguments to another function
# def hi():
#     print("I am from HI")
# def usit(a):
#     #print(a)
#     a()
# usit(hi)

# 4. We can Return a Function From another function
def outerFun():
    print("I am in OuterFuntion")
    def innerFun():
        print("I am from Inner ")
    return innerFun
res=outerFun()
res()

#5. Clousore

def outerFun(a):
    print("I am in Outer",a)
    def innerFun():
        print("I am in Inner",a)
    return innerFun
res=outerFun(10)
res()
