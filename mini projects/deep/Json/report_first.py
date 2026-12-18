import json 
from collections import Counter 

with open("grocery002.json", "r", encoding = "utf-8") as f: 
    loaded = json.load(f) 

    
# Totals by name 
totals = Counter()
for entry in loaded:
    totals[entry["name"]] += entry["qty"] 
    
# 1. Unique products 
print(f"Unique products: {len(totals)}") 

# 2. Total quantity 
print(f"Total items: {totals.total()}") 

# 3. Most expensive
most_expensive = max(loaded, key = lambda item: item["price"]) 
print(f"Most expensive: {most_expensive['name']} at $ {most_expensive['price']}") 

report002 = f"""
Grocery Report:
==============
Unique products: {len(totals)}"
Total quantity: {totals.total()}"
Most expensive: {most_expensive['name']} at $ {most_expensive['price']} 
\nfull list (A - Z):
"""

# 4. Alphabetical list
print(f"\nFull list (A - Z):") 
for name, qty in sorted(totals.items()):  
    report002 += f" {name}: {qty}\n"           # You should put items in report!
    
# Total cost:
total_cost = 0 
for item in loaded:
    item_cost = item["price"] * item["qty"]
    total_cost += item_cost
print(f"\nTotal cost: {total_cost}")  

# save in txt format 
with open("report002.txt", "w", encoding = "utf-8") as f: 
    f.write(report002)   
print(f"Bill saved!") 