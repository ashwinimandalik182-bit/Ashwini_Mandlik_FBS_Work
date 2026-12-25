def palindrome(n):
    org = n
    rev = 0

    while n > 0:
        rem = n % 10
        rev = rev * 10 + rem
        n = n // 10

    if org == rev:
        print("Palindrome")
    else:
        print("Not Palindrome")

n = int(input("Enter number: "))
palindrome(n)