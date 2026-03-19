rent= float(input("Enter your Hostel / Flat Rent ="))
food= float(input("Enter the amount of ordered food ="))
electric_units= float(input("Enter the amount of electric units consumed ="))
electric_unit_charge = float(input("Enter the amount of electric unit charge ="))
persons = int(input("Enter the number of persons living with you ="))

total= electric_units * electric_unit_charge  
final = (food + rent + total) / persons
print("Amount to be paid by each person = ₹", round(final, 2))