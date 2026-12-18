def add_item(grocery, item, qty = 1):
    if item in grocery:
        grocery[item] += qty
    
    else: 
        grocery[item] = qty    
        print(f"Added {qty} {item}")
        return grocery  
        
def remove_item_safe(grocery, item): 
    if grocery: 
        del grocery[item] 
        print(f"Deleted {item}")  
    else: 
        print("Grocery is empty")
        return grocery  
def show(grocery):
    if len(grocery) != 0:
        for i, item in enumerate(grocery, start = 1):
            print(i, item) 
                
    else: 
        print("Usage: grocery is empty")
    
def sort_list(grocery):
    for i, item in enumerate(sorted(grocery), start = 1):
        print(i, item) 
    print("Sorted alphabetically")               
        
def main():
    grocery = {} 
    while True: 
        cmd = input("> (Enter command, item and the qty): ").strip()
        if cmd == "quit":
            break 
        if not cmd:
            continue 
             
        parts = cmd.split(maxsplit = 2)
        command = parts[0]           
        if command == "remove":
            if len(parts) < 2:
                print("Usage: remove <item>") 
                continue 
            item = parts[1]
            if item in grocery:
                remove_item_safe(grocery, item) 
                
            else: 
                print(f"{item} is not in grocery")   
                
        elif command == "add":
            if len(parts) > 2:
                item = parts[1] 
                try:
                    qty = int(parts[2])
                    if qty > 0:  
                        add_item(grocery, item, qty)
                    else: 
                        print("Usage: qty must be greater than 0") 
                except ValueError:
                    print("Usage: <qty> must be a number")      
            else: 
                print(f"Usage: <item> qty")  
            
        elif command == "sort":
            sort_list(grocery)                   
                                               
        elif command == "show":
            show(grocery)
                    
        else: 
            print(f"Unknown command: {command}")         
                    
main()          