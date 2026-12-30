# Create an outer function that contains an inner function. Return the inner
#  function and execute it outside the outer function.
def outterFun():
   # print("This is From Outer")
    def inner():
        print("This is From Innner")
    return inner
res=outterFun()
# print(res())
res()
