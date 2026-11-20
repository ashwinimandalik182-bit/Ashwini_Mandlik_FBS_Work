li=[1,4,7,9,67,74,90,56]
st=0
end=len(li)-1
tar=int(input("Enter Number   "))
while st<=end:
    mid=(st+end)//2
    if tar==li[mid]:
        print(f"Elemnt Found at index {li.index(tar)}")
        break
    elif tar>li[mid]:
        st=mid+1
    else:
        end=mid-1
else:
    print(f"target Element {tar} Not Found ")