shape=input("Enter shape (rectangle, circle): ")
if shape=="rectangle":
    length=int(input("Enter length:"))
    breadth=int(input("Enter breadth:"))
    area=length*breadth
    print("Area of rectangle is:", area)
    perimeter=2*(length+breadth)
    print("Perimeter of rectangle is:", perimeter)
elif shape=="circle":
    radius=float(input("Enter radius:"))
    area=3.14*radius*radius
    print("Area of circle is:", area)
    perimeter=2*3.14*radius
    print("Perimeter of circle is:", perimeter)