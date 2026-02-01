b=int(input("Enter units consumed: "))
if b<=100:
    bill=b*4.5
elif b<=200:
    bill=100*4.5+(b-100)*6
else:
    bill=100*4.5+100*6+(b-200)*8
print("Electricity bill is:",bill)      