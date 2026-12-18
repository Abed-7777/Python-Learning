import json 

with open("grocery002.json", "r", encoding = "utf-8") as f: 
    loaded = json.load(f)
    
prices = {"cheese": 5.5, "milk": 2.5, "agg": 1.2, "bread": 3.0}

for item in loaded: 
    item["price"] = prices[item["name"]]
    
most_expensive = max(loaded, key = lambda item: item["price"])  

print(f"Most expensive: {most_expensive['name']} at $ {most_expensive['price']}")   

for item in loaded:
    print(f"{item['name']}: {item['price']} x {item['qty']}")     