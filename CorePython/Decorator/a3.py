# 3 We can Pass the function as arguments to another function
def hi():
    print("I am from HI")
def usit(a):
    #print(a)
    print("I am from Us it")
    a()
usit(hi)