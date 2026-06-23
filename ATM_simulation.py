balance = 10000
print("welcome to the atm system")
print("check balance")
print("withdraw money")
print("deposit money")
option = int(input("enter your option:"))
if option == 1:
    print("your balance is:", balance)
elif option == 2:
    amount = int(input("enter the amount to withdraw:"))
    if amount > balance:
        print("insufficient balance")
    else:
        balance -= amount
        print("withdrawal successful. your new balance is:", balance)
elif option == 3:
    amount = int(input("enter the amount to deposit:"))
    balance += amount
    print("deposit successful. your new balance is:", balance)
else:
    print("invalid opttion")





