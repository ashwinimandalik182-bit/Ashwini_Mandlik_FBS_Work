# Q.2
n= int ( input("Enter the No Of Students:"))
t_per=0
for i in range(1,n+1):
    total=0
    print("Enter Marks Of Students:",i)
    for j in range(1,6+1):
        marks = int ( input("Entter the Subject Marks:"))
        total=total+marks
    per=total/6
    print("Subject :",i,"Percentage :",per,"%")
    t_per=t_per + per
avg_per=t_per/n
print("Average Percentage :",avg_per,"%")
