n = int(input("Enter an integer: "))
count = 0
for i in range(1, n + 1):
    if n % i == 0:
        count += 1
print("Number of factors:", count)
