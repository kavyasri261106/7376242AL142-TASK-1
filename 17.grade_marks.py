n=int(input("Enter a number: "))
if 100<n<0:
    print("Invalid mark")
elif n>=90:
    print("Grade A")
elif n>=80:
    print("Grade B")
elif n>=70:
    print("Grade C")
elif n>=60:
    print("Grade D")
elif n>=50:
    print("Grade E")
else:
    print("Grade F")