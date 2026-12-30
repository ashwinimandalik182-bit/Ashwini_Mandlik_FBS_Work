# Create an outer function that accepts one number and returns an inner function.
# The inner function should multiply the given number by another number.

def outer(n):
    def inner():
        for i in range(1,11):
            mult=n*i
            print(mult)
    return inner
x=outer(4)
x()