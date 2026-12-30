# Create an outer function that accepts a name and returns an inner function.
#  The inner function should print the name.
name=input("Enter Name")
def outer(name):

    def inner():
        print("Hello",name)
    return inner
ans=outer(name)
ans()
