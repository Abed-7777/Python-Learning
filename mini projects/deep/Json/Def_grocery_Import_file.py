import json

def load_data(filename):
    with open(filename, "r") as f:
        return json.load(f)

def compute_totals(data):
    return sum(item["price"] * item["qty"] for item in data)

def build_report(data, totals):
    lines = []
    for item in data:
        lines.append(f"{item['name']}: {item['qty']} x ${item['price']}")
    lines.append(f"TOTAL: ${totals:.2f}") 
    return "\n".join(lines)

def main():
    data = load_data("grocery002.json")
    totals = compute_totals(data)
    report = build_report(data, totals) 
    print(report)

if __name__ == "__main__":
    main()
