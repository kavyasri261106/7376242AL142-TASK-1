a=int(input("Enter balance amount: "))
b=int(input("Enter withdrawal amount: "))
if a%100!=0:
    print("Invalid amount")
elif b>a:
    print("Insufficient balance")
elif (a-b)<500:
    print("Withdrawal not allowed. Minimum balance of 500 required.")
else:
    print("Withdrawal successful")