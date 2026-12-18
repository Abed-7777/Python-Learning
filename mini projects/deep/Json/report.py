import json 
import sys 
from collections import Counter 

filename = sys.argv[1] if len(sys.argv) > 1 else "grocery002.json"

try:
    with open(filename, "r", encoding ="utf-8") as f: 
        loaded = json.load(f)
except FileNotFoundError:
    print(f"File '{filename}' not found. Check the path") 
    sys.exit(1)
except json.JSONDecodeError:
    print(f"File is not valid json")
    sys.exit(1) 
                    
totals = Counter()
for entry in loaded:
    totals[entry["name"]] += entry["qty"] 
    
report = f"""
Grocery Report - (report_sys002) 
=============================
Unique Products: {len(totals)}
Total Items: {totals.total()}
Totals Cost: {sum(e['qty'] * e['price'] for e in loaded):.2f} 
\nGrocery List:
"""

for name, qty in sorted(totals.items()):
    report += f"{name}: {qty}\n" 
    
with open("report_sys002.txt", "w", encoding = "utf-8") as f: 
    f.write(report)     
    
print(report)             