import json
from collections import Counter

with open("grocery002.json", "r", encoding = "utf-8") as f:
    loaded = json.load(f)

totals = Counter()
for entry in loaded:
    totals[entry["name"]] += entry["qty"]

with open("results.txt", "w", encoding = "utf-8") as f:
    f.write(f"The Grocery List:\n")
    for name, qty in totals.most_common():
        f.write(f"{name}: {qty}\n")

print("Done! Check output.txt")
