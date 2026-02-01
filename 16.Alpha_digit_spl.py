a=input("Enter a character: ")
if a>='0' and a<='9':
    print(a,"is a digit")
elif (a>='a' and a<='z') or (a>='A' and a<='Z'):
    print(a,"is an alphabet")
else:
    print(a,"is a special character")