def bank_acc(balnce):
    def deposit(amount):
        nonlocal balnce
        balnce+=amount
        print("Balnce",balnce)
    return deposit
amt=bank_acc(1000)
amt(100)
amt(1880)
amt(20)