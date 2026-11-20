li=[2,4,6,8,4]
left=0
right=len(li)-1
print(f"Before Reversing the List:{li}")
while left<=right:
    li[left],li[right]=li[right],li[left]
    left+=1
    right-=1
print(f"After Reversing the list:{li}")  