a = int(input("Enter base (a): "))
b = int(input("Enter power (b): "))

result = 1

for i in range(b):
    result *= a

print(a, "^", b, "=", result)
