# #  print 1 to 5 numbers without using recursive fnx
# def numbers():
#     for i in range(1, 6):
#         print(i)

# numbers()

# using Recursive Function
def numbers(n):
    if n == 6: # Base condtion
        return

    print(n)
    numbers(n + 1) # Function Call itself

numbers(1)