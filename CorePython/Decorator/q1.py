# Q1. Create a decorator that prints "Before Function" before executing the original function.
def before(func):
    print("Hello Python",func)
    def origial():
        print("I am in Fucntion",func)
        
    return origial
res=before(10)
res()