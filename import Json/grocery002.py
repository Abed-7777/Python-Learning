import json 

grocery = [
    {"name": "cheese", "qty": 9, "price": 9.9},
    {"name": "milk", "qty": 5, "price": 2.5},
    {"name": "egg", "qty": 3, "price": 1.2},
    {"name": "bread", "qty": 1, "price": 3.0},
    {"name": "orange", "qty": 4, "price": 0.7}
]


with open("grocery002.json", "w", encoding = "utf-8") as f: 
    json.dump(grocery, f)
    
print("Saved!")       