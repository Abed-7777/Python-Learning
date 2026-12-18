import json 
import sys 
from collections import Counter     
        
def load_data(j_file):
    filename = sys.argv[1] if len(sys.argv) > 1 else j_file 
    try: 
        with open(filename, "r", encoding ="utf-8") as f: 
            return json.load(f) 
    except FileNotFoundError:
        print(f"File {filename} is not found, check the path") 
        return [] 
    except json.JSONDecodeError:
        print(f"File {filename} is not valid JSON")
        return []           
        
def compute_totals(data):
    totals = Counter()
    for entry in data: 
        totals[entry["name"]] += entry["qty"]     
    return totals 

def build_report(data, totals): 
    report = f"""
    Grocery Report:
    ====================================
    Unique Products: {len(totals)} 
    Totals Items:    {totals.total()}
    Totals Cost:     {sum(e['qty'] * e['price'] for e in data):.2f}
      
    Grocery List:
    """ 

    for name, qty in sorted(totals.items()):   
        report += f"{name}: {qty}\n"
    return report  
   
def print_report(report): 
    print(report) 
    
def main():
    data = load_data("grocery002.json")
    totals = compute_totals(data)
    report = build_report(data, totals) 
    print_report(report) 
    
if __name__ == "__main__":
    main() 
    
      

                           