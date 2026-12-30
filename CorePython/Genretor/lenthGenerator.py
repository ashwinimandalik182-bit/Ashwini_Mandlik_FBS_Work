words = ["Python", "Java", "Programming", "SQL"]
def lenGen():
    for i in words:
        length=len(i)
        yield length
l=lenGen()
for num in l:
    print(num)