sumBilling = 0
sumTax = 0
while True:
    sTime = int(input("Enter start time: "))
    if sTime == -99:
        break 
    pulse = int(input("Enter Pulse: "))
    day = int(input("Enter Day: "))
    if(sTime == 23) or (sTime >= 0 and sTime <= 8):
        cost = pulse * 46 * 0.5
    else: 
        cost = pulse * 46
    if day == 7:
        cost = cost * 0.75
    tax = cost * 0.04
    billing = cost - tax
    print("Cost is ", cost, "Tax is ", tax, "Billing is ", billing)
    sumTax += tax
    sumBilling += billing
print("Sum Tax is ", sumTax, "sum Billing is ", sumBilling)            
