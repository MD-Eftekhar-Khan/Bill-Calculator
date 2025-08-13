# Inputs we need from the user
# Total Rent
# Total Food ordered for snack
# Electricity units spend
# Charge per unit
# Person living in room/flat

# Output
# Total amount you've to pay

rent = int(input("Enter house total rent " ))
foodBill = int(input("Enter your snack bill "))
spendElectricity = int(input("Enter your Spent Electricity(Units) "))
chargeUnit = int(input("Enter Electricity per unit price "))
livePerson = int(input("How many person living in the room/flat? "))

electricityBill = spendElectricity*chargeUnit

totalBill = rent + foodBill + electricityBill
average = totalBill//3
print("Every individual is required to pay:",average,"Taka")


