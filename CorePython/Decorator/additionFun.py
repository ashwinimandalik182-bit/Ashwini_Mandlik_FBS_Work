# Create an outer function that accepts two numbers and returns an inner function.
# The inner function should calculate and print their addition.
def outer(a,b):
    
    def inner():
        to=a+b
        print(to)
    return inner
a=int(input("enter no:"))
b=int(input("enter no:"))
x=outer(a,b)
x()
