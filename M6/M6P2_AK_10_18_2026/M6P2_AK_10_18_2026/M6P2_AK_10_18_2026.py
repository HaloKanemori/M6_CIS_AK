
#M6P2: Part # & Unit Cost

#Input
part_number = int(input("Enter part number: "))
quantity = int(input("Enter quantity: "))

#Procss
if part_number == 10 or part_number == 55:
    unit_cost = 1.00
elif part_number == 99:
    unit_cost = 2.00
elif part_number == 80 or part_number == 70:
    unit_cost = 3.00
else:
    unit_cost = 5.00

total_cost = quantity * unit_cost

#Output
print()
print("Part Number:", part_number)
print("Unit Cost:  ", f"${unit_cost:6.2f}")
print("Total Cost: ", f"${total_cost:6.2f}")

