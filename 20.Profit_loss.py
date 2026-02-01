cp=int(input("Enter cost price: "))
sp=int(input("Enter selling price: "))
if sp>cp:
    print("Profit of:",sp-cp)
elif cp>sp:
    print("Loss of:",cp-sp)
else:
    print("No profit no loss")