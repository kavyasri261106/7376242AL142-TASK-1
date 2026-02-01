a=int(input("Enter side a:"))
b=int(input("Enter side b:"))
c=int(input("Enter side c:"))
if a+b+c==180 and a>0 and b>0 and c>0:
    print("Valid triangle")
else:
    print("Invalid triangle")