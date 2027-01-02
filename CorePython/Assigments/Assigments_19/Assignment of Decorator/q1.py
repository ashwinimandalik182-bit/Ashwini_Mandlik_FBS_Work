def decorator(func):
    print("I am in decorator")

    def cal(*a):
        print("Calculating result..")
        res=func(*a)
        print(res)
        print("Fetching from cache....")
        return res
    
    return cal
@decorator
def sq(a):
    return a*a

print(sq(5))