n = int(input("Enter an integer: "))
sum_factors = 0
for i in range(1, n):
    if n % i == 0:
        sum_factors += i
if sum_factors == n:
    print("Perfect number")
else:
    print("Not a perfect number")
