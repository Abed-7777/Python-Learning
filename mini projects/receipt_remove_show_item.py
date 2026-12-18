def receipt(menu): 
    
    cart = []
    total = 0
    item = ""
    
    print(f"📋 MENU:", menu, sep ="\n")
    
    while item != "done":
        item = input("Enter item, 'remove ITEM', 'show', or 'done': ") 
        if item.startswith("remove"):
            target = item[7:]       # get the item name after "remove"
            found = False 
            
            for i, (name, qty) in enumerate(cart):
                if name == target:
                    total -= menu[name] * qty 
                    cart.pop(i)
                    print(f" 🗑️  Removed {qty} x {target}") 
                    found = True 
                    break 
                if not found: 
                    print(f" ❌ '{target}' not in cart") 
                    
        elif item == "show": 
            print("\n 🛒 CURRENT CART: ")
            for name, qty in cart: 
                print(f" {qty} x {name} - $ {menu[name] * qty:.2f}")
            print(f" Total: $ {total:.2f}\n" + "-" * 60) 
            
        elif item in menu: 
            qty = int(input(f"How many {item}s: "))
            cart.append((item, qty))
            total += menu[item] * qty  
            print(f" ✅ Added {qty} x {item} ($ {menu[item]:.2f} each) - Total so far: $ {total:.2f}")
            print("-" * 60) 
                                                      
        elif item != "done":
            print(f"'{item}' is not in the cart!")
                
    print(f"\nReceipt: \nCart: {cart}, \nTotal price: {total:.2f}") 
menu = {"burger": 5.99, "pizza": 8.49, "fries": 2.99, "cola": 1.99, "coffee": 3.49} 
receipt(menu) 
        