import json 

grocery = {"apple": 3, "orange": 4}

with open("grocery.json", "w") as f:
    json.dump(grocery, f)
    
print("Saved!")      
  