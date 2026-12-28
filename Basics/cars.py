# The main listL
cars = ["Ford", "Volvo", "BMW"]
# List for remove items:
to_remove = ["Volvo", "BMW"]

for car in to_remove:
    if car in cars:
        cars.remove(car)
        
print(cars)      # ["Ford"]  
