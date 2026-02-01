a=int(input("Enter first root:"))
b=int(input("Enter second root:"))
c=int(input("Enter coefficient a:"))
d=b**2-4*c*a
if d>0:
    print("Real and distinct roots")
elif d==0:
    print("Real and equal roots")
else:
    print("Imaginary roots")