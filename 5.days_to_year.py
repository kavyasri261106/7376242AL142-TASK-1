d = int(input("Enter total days: "))

years = d // 365
d = d % 365

weeks = d // 7
days = d % 7

print(years, "years", weeks, "weeks", days, "days")
