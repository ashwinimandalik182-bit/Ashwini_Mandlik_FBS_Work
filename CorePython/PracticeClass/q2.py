# sum of first and last digit
no=1356
last=no%10
while no>10:
    no=no//10
    fisrt=no
print("Sum of First and Last : ",last+fisrt)