words = ["Python", "Java", "Programming", "SQL"]
def lenGenra():
    for i in words:
        length=len(i)
        yield length  
l=lenGenra()
for num in l:
    print(num)