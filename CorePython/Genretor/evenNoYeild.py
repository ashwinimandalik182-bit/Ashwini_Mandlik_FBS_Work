# Q2. Create a generator function that yields even numbers from 1 to 20

def evenNum():
    for i in range(1,21):
        if i%2==0:
            yield i
num=evenNum()
for n in num:
    print(n)