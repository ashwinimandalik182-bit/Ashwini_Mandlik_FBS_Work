# Q3. Create a generator that yields the square of numbers from 1 to 10.
def square():
    for i in range(1,11):
        sq = i * i
        yield sq
sqr=square()
for n in sqr:
    print(n)