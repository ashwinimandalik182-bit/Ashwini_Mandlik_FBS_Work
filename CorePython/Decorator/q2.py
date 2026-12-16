# Q2. Create a decorator that prints "After Function" after executing the original function.
def aftr(demo):

    
    def origial():
        demo()
        print("after Fucntion")
        
    return origial
@aftr
def demo():
    print("Hello Python")
demo()
# res=before(demo)
# res()