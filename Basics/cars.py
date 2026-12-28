cars = ["Ford", "Volvo", "BMW"]

to_remove = ["Volvo", "BMW"]

for car in to_remove:
    if car in cars:
        cars.remove(car)
        
print(cars)        