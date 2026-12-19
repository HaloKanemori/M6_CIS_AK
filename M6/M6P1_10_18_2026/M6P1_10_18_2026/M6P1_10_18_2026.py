#M6P1: Widget Price

#Input
quantity = int(input("Enter quantity of widgets: "))

#Process
if quantity > 10000:
    price = 10.00
elif quantity >= 5000:
    price = 20.00
else:
    price = 30.00

extended_price = quantity * price
tax = extended_price * 0.07
total = extended_price + tax

#Output
print()
print("Extended Price:", f"${extended_price:10.2f}")
print("Tax Amount:    ", f"${tax:10.2f}")
print("Total:         ", f"${total:10.2f}")

