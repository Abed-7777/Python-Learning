import json
from operator import itemgetter

items = [
    {"name": "milk", "qty": 2}, 
    {"name": "bread", "qty": 1},
    {"name": "cheese", "qty": 9},
    {"name": "egg", "qty": 3} 
] 

# save it 
with open("grocery003.json", "w", encoding = "utf-8") as f: 
    json.dump(items, f, indent = 4)
    
print("Saved!")
    

# load it 
with open("grocery003.json", "r", encoding = "utf-8") as f: 
    loaded = json.load(f) 
        
print(loaded)
print(type(items)) 

# append
items.append({"name": "milk", "qty": 3})

# save again
with open("grocery003.json", "w", encoding = "utf = 8") as f: 
    json.dump(items, f, indent = 4)
 
print("Saved!")      
    
# load it again    
with open("grocery003.json", "r", encoding = "utf=8") as f: 
    loaded = json.load(f)
    
print(loaded)
print(type(loaded))
         
# qty < 2:
n = 0     
for item in items: 
    if item["qty"] >= 2:
        n += 1
        print(f"{n}. {item['name']}: {item['qty']}") 

# total way 1 
total = 0
for item in loaded: 
    total += item["qty"]
print(f"Total items: {total}")       

# total way 2                
total = sum(item["qty"] for item in loaded)
print("-" * 60) 
print(f"Total: {total}")

# total way 3
counts = {}
for item in loaded:
    name = item["name"]
    counts[name] = counts.get(name, 0) + item["qty"] 
print(f"!!!{counts}")

# total way 4
counts = {}
for item in loaded:
    name = item["name"]  
    if name in counts: 
        counts[name] = counts[name] + item["qty"]
    else: 
        counts[name] = item["qty"] 

print("=" * 60)         
print(counts)  
print(loaded)        
 
for name in sorted(counts): 
    print(f"{name}: {counts[name]}")
     
print("=" * 60)     
for name, qty in sorted(counts.items(), key = lambda x: x[1], reverse = True):
    print(f"{name}: {qty}")
       
    
print("=" * 60)     
for name, qty in sorted(counts.items(), key = lambda x: len(x[0]), reverse = True):
    print(f"{name}: {qty}")  
    
print("=" * 60)     
for name, qty in sorted(counts.items(), key = lambda x: (len(x[0]), x[1]), reverse = True):
    print(f"{name}: {qty}")  
    
print("*" * 60)
with open("grocery003.json", "r", encoding = "utf-8") as f: 
    items = json.load(f)
    
for entry in sorted(items, key = itemgetter("qty"), reverse = True):
    print(f"{entry['name']}: {entry['qty']}")     

print("*" * 60)
for entry in sorted(items, key = itemgetter("qty", "name"), reverse = True):
    print(f"{entry['name']}: {entry['qty']}") 

print("*" * 60)
for entry in sorted(items, key = lambda x: (-x["qty"], x["name"])):
    print(f"{entry['name']}: {entry['qty']}")                              