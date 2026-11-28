venue = float(input("Enter venue cost: "))
equipment = float(input("Enter equipment cost: "))
food = float(input("Enter food cost: "))
transport = float(input("Enter transport cost: "))
certificates = float(input("Enter certificate cost: "))
participants = int(input("Enter number of participants: "))
sponsorship = float(input("Enter sponsorship amount: "))

total_cost = venue + equipment + food + transport + certificates
remaining = total_cost - sponsorship

if remaining > 0:
    contribution = remaining / participants
else:
    contribution = 0

print("Total Event Cost =", total_cost)
print("Sponsorship =", sponsorship)
print("Participant Contribution =", contribution)

if sponsorship >= total_cost:
    print("Event expenses fully covered")
else:
    print("Additional amount required")