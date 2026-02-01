a=int(input("Enter a:"))
b=int(input("Enter b:"))
c=a+b
d=a*b
if c>d:
    print("Sum is greater than product")
elif c<d:
    print("Product is greater than sum")
else:
    print("Sum and product are equal")