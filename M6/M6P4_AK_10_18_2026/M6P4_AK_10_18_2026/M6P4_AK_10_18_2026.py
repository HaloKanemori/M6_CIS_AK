
#M6P4: Concert Ticket

#Input
quantity = int(input("Enter number of concert tickets: "))

#Process
if quantity >= 25:
    price = 50.00
elif quantity >= 10:
    price = 60.00
elif quantity >= 5:
    price = 70.00
else:
    price = 75.00

total_cost = quantity * price

#Output
print()
print("Number of Tickets:", quantity)
print("Price Per Ticket: ", f"${price:7.2f}")
print("Total Cost:       ", f"${total_cost:7.2f}")
