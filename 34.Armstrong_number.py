n = int(input("Enter an integer: "))
temp = n
digits = len(str(n))
armstrong_sum = 0
while temp > 0:
    digit = temp % 10
    armstrong_sum += digit ** digits
    temp //= 10
if n == armstrong_sum:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
