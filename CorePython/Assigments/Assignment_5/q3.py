n = int (input ("Enter the No of Passengers:"))
cost=float(input("Enter per ticket cost:"))
total_amt=0
for i in range(1,n+1):
    age=int(input("Enter age of Passenger :"))
    if age<12:
        amt=cost-(cost*30/100)
    elif age>59:
        amt=cost-(cost*50/100)
    else:
        amt=cost
    print("Passenger",i,"Ticket Amount :",amt)
    total_amt=total_amt+amt
    print("Total Amount:",total_amt)