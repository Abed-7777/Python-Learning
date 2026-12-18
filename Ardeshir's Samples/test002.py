# --- discount function ---
def calculate_discount(price: float) -> float:
    """"calculate discount based on price rules."""
    if price < 100:
        return price * 0.2
    return 20 + (price - 100) * 0.3
    


# --- Test ---
# no membership
assert (50 - calculate_discount(50)) == 40
assert (100 - calculate_discount(100)) == 80
assert (150 - calculate_discount(150)) == 115

# with membership
assert (40 - calculate_discount(40)) == 32
assert (80 - calculate_discount(80)) == 64
assert (115 -calculate_discount(115)) == 90.5

print("✅All Tests Passed!")

# ------------------------------------------
# --- main program ---
# Ask for the price until the user inter a valid number
while True:
    try:
        price = float(input("Enter the price: "))
        break
    except:
        print("Inter a valid number!")

final_price = price - calculate_discount(price)

