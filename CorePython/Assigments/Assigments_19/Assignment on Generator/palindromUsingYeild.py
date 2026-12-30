def palindrome():
    num=1
    while True:
        reverse=int(str(num)[::-1])
        if num==reverse:
            yield num
        num+=1
gen = palindrome()
for i in range(20):
    print(next(gen))
