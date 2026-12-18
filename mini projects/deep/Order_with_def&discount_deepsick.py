def get_prices():           # your input loop, returns cart
    cart = []        
    while True: 
        try:
            price = input("Enter price: ").lower()
            if price == "done":
                break 
            price = float(price)  
            cart.append(price)
        except ValueError:
            print("Enter number")    
    return cart 
    
def analyze(cart):         # returns total, max, min, avg, over_50 
    if not cart: 
            return 0, None, None ,0, 0 
    total = 0
    count = 0
    min_price = None
    max_price = None  
    over_50 = 0
    for price in cart:
        if max_price is None or price > max_price:
            max_price = price 
        if min_price is None or price < min_price: 
            min_price = price
        if price > 50:
            over_50 += 1 
        total += price 
        count += 1  
    return total, max_price, min_price, over_50, count  

def apply_discount(total): 
    """10% off when the order exceeds 50, otherwise no discount."""
    
    if total > 50:
        return round(total * 0.9, 2) # total %10 off 
    return total 
def show(stats):                 
    total, max_price, min_price, over_50, count = stats  
    discounted = apply_discount(total) 
    if max_price is None:  
        print("Cart is empty - Nothing to show.")
        return  
    print(f"Items: {count}\nTotal: {total:.2f}\nMost expensive: {max_price:.2f}\nCheapest: {min_price:.2f}\nAverage: {round(total / count, 2)}\nItem over 50: {over_50}\nDiscounted: {discounted:.2f}")

def main():    
    cart = get_prices()
    stats = analyze(cart)
    show(stats) 
    
if __name__ == "__main__":
    main()                                