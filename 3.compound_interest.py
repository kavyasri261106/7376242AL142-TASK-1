p=int(input("Enter principle amount: "))
r=float(input("Enter rate of interest:"))
t=int(input("Enter time in years:"))
ci=p*(1+r/100)**t-p
print("compound Interest is:", ci)