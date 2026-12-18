while True:
    rateConsumption = int(input("Enter the Rate of consumption: "))
    if rateConsumption < 0 :
        break
    type1 = input("Enter type: ")
    if type1 == "H" or type1 == "h" :
        billing = rateConsumption / 100 * 500
    elif type1 == "I" or type1 == "i" :
        if rateConsumption <= 4000000 :
            billing = rateConsumption / 100 * 750 
        else: 
            billing = (rateConsumption - 4000000) * 750 * 0.00025 + 4000000 / 100 * 750
    elif type1 == "E" or type1 == "e" :
        if rateConsumption <= 2000000 :
            billing = rateConsumption / 1500 * 600
        else: 
            billing = (rateConsumption - 2000000) * 600 * 0.00002 + 2000000 / 1500 * 600
    print("Billing is ", billing)                                