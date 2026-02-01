n = int(input("Enter an integer N:"))
d = int(input("Enter digit D:"))

count = 0
if n == 0 and d == 0:
    count = 1
else:
    while n > 0:
        digit = n % 10

        if digit == d:
            count += 1

        n //= 10

print("Occurrence count:", count)
