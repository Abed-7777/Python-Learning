def calInsurance(percent, salary):
    insuranceType = (7, 9, 10)
    if percent in insuranceType:
        return salary * percent / 100
    else: 
        return 0
salary = int(input("Enter salary: "))
percent = int(input("Enter percent: "))
print(f"Insurance is {calInsurance(percent, salary):.2f}") 
    