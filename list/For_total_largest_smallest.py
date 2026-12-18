numbers = [7, 12, 5, 23, 18, 3]
total = 0

for n in numbers:
    total += n 
    
largest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n 
        
smallest = numbers[0]
for n in numbers: 
    if n < smallest: 
        smallest = n 
        
print(f"The total: {total}")
print(f"The Largest: {largest}")
print(f"The Smallest: {smallest}")                    
    