n = int(input("Enter n: "))

print("Prime numbers between 1 and", n, "are:")

for num in range(2, n + 1):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num, end=" ")
