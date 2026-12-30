# Create a generator that yields cubes of numbers from 1 to 10.
def cube():
    for i in range(1,11):
        c=i*i*i
        yield c
cu=cube()
for num in cu:
    print(num)