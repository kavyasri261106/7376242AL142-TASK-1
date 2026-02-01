n = int(input("Enter an integer: "))
temp = n
strong_sum = 0

while temp > 0:
    digit = temp % 10

    fact = 1
    for i in range(1, digit + 1):
        fact *= i

    strong_sum += fact
    temp //= 10

if n == strong_sum:
    print("Strong number")
else:
    print("Not a strong number")
