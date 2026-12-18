def receipt(menu):
    
    cart = []
    total = 0
    item = ""
    
    print(f"📋 MENU:", menu, sep ="\n")
    
    while item != "done":
        item = input("Enter 'item to add to cart' or 'done to exit': ") 
        if item in menu:
            qty = int(input(f"How many {item}s: "))
            cart.append((item, qty))
            total += menu[item] * qty 
            print(f"✅ Added {qty} x {item} ($ {menu[item]:.2f}) = Total so far {total:.2f}")
            print("-" * 60)

        elif item != "done":
            print(f"'{item}' not in menu")
    print(f" 📋 RECEIPT: ")         
    for item, qty in cart: 
        print(f" {qty} x {item} $ {menu[item] * qty:.2f}")             
    print(f"{'-' * 30} \n Total: $ {total:.2f}") 
menu = {"burger": 5.99, "pizza": 8.49, "fries": 2.99, "cola": 1.99, "coffee": 3.49}
receipt(menu)
        