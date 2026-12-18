# the car list:
car_dict = {101:{"brand": "Ford", "price": 30000}, 102:{"brand": "Volvo", "price": 50000}, 103:{"brand": "BMW", "price": 70000}}

# inter the car code:
while True:
    try:
        car_code = int(input("inter the car code: "))
        break
    except ValueError:
        print("inter a valid number!")
        
# inter the car amount:
while True:
    try:
        car_amount = int(input("inter the car amount: "))
        break
    except ValueError:
        print("inter a valid number!")   
        
# calculation:
car_brand = car_dict[car_code]["brand"]
car_price = car_dict[car_code]["price"]

total_price = car_amount * car_price

print(f"{car_amount} {car_brand}: {total_price:.2f} $")    
            