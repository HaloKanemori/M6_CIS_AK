
#M6P3: CD Interest Calc

#Input
principle = float(input("Enter CD principal amount: "))
years = int(input("Enter years to maturity: "))

#Process
if principle > 100000:
    if years == 5:
        interest_rate = 0.06
    else:
        interest_rate = 0.02
elif principle >= 50000 and principle <= 100000:
    if years == 10:
        interest_rate = 0.05
    elif years == 5:
        interest_rate = 0.04
    else:
        interest_rate = 0.02
else:
    interest_rate = 0.02

interest = principle * interest_rate

#Output
print()
print("Principle:            ", f"${principle:10.2f}")
print("Interest Rate:         ", f"{interest_rate * 100:10.2f}%")
print("First Year Interest:  ", f"${interest:10.2f}")
