words = ["Python", "Java", "Programming", "SQL"]
def lenGenr():
    for i in words:
        length=len(i)
        yield length  
l=lenGenr()
for num in l:
    print(num)