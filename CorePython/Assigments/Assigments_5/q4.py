st= int(input("Enter the starting Number:"))
end=int(input("Enter Ending Number:"))
print("Armmstrong Number are:")
for num in range(st,end+1):
    temp=num
    power=len(str(num))
    total=0
    while temp>0:
        digit=temp%10
        total=total+digit**power
        temp=temp//10
    if total==num:
        print(num)