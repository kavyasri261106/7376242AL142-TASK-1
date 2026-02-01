n=int(input("Enter a number:"))
rev=0
temp=n
while temp>0:
    digit=temp%10
    rev=rev*10+digit
    temp//=10
print("The reverse of the number is:",rev)
if rev==n:
    print(n,"is a palindrome number")
else:
    print(n,"is not a palindrome number")