inventory = {
    "games": {
        "Elden Ring": {"price": 59.99, "stock": 10},
        "Minecraft": { "price": 29.99, "stock": 50}
    },
    "consoles": {
        "PS5": {"price": 499.99, "stock": 5},
        "Xbox Series X": {"price": 479.99, "stock": 7}
    },
    "accessories": {
        "DualSense Controller": {"price": 69.99, "stock": 25},
        "SteelSeries Headset": {"price": 149.99, "stock": 12}
    }
}

def show_inventory(items):
    for category, category_items in items.items():
        for name, details in category_items.items():
            price = details["price"]
            stock = details["stock"]
            print(f"{category}: {name} -> ${price} ({stock} in stock)")
            
def low_stock(inventory, threshold= 10):
    for category, category_items in inventory.items():
        for name, details in category_items.items():
            stock = details["stock"]
            if stock <= threshold:
                print(f"LOW STOCK: {name} - only {stock} left!")                  
        
show_inventory(inventory) 
low_stock(inventory)               