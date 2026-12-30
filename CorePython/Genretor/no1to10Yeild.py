# Q1. Create a generator function that yields numbers from 1 to 10.
def gen():
    for i in range(1,11):
      yield i

g=gen()
for n in g:
    print(n)