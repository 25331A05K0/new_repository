p=int(input("Enter the principle value: "))
r=int(input("Enter rate: "))
t=int(input("Enter time: "))
ci = p * (1 + r/100)**t - p
print("Compound interest:",ci)
