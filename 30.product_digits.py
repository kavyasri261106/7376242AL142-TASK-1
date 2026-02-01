n=int(input("Enter a number:"))
sum=1
while n>0:
    digit=n%10
    sum*=digit
    n//=10
print("The product of the digits is:",sum)