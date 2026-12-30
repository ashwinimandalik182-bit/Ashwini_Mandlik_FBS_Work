# Create one outer function containing two inner functions:
# - addition() should perform addition.
# # - subtraction() should perform subtraction.

def outer(a,b):
    def addition():
        t=a+b
        print(t)
    def substraction():
        s=a-b
        print(s)
    return addition , substraction
a=int(input("enter no:"))
b=int(input("enter no:"))
x,y=outer(a,b)
x()
y()