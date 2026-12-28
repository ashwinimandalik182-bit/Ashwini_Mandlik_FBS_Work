# 4. We can Return a Function From another function
def outerFun():
    print("I am in OuterFuntion")
    def innerFun():
        print("I am from Inner ")
    return innerFun
res=outerFun()
res()
