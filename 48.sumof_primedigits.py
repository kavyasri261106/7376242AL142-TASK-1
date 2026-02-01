n = int(input("Enter an integer: "))

temp = n
prime_digit_sum = 0

while temp > 0:
    digit = temp % 10

    if digit in (2, 3, 5, 7):
        prime_digit_sum += digit

    temp //= 10

print("Sum of prime digits:", prime_digit_sum)
