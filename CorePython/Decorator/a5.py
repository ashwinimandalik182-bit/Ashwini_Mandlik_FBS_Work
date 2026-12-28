#5. Clousore
def outerFun(a):
    print("I am in Outer",a)
    def innerFun():
        print("I am in Inner",a)
    return innerFun
res=outerFun(10)
res()
