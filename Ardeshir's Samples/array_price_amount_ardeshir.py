# Product database
PRODUCTS = {
    101: {"name": "biscuit", "price": 1000},
    102: {"name": "pasta", "price": 2500},
    103: {"name": "juice", "price": 1500},
}

def get_valid_int(prompt):
    """Keep asking until a valid integer is entered.""" 
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Enter a valid number!")

def get_product_info(code):
    """Return product info or None if code not found."""
    return PRODUCTS.get(code)

def calculate_total(price, amount):
    """Return total price."""
    return price * amount

while True:
    code = get_valid_int("Enter the product code: ")
    product = get_product_info(code) 
    if product:
        break
    print("Product not found! Try again.")

# Ask for product amount
amount = get_valid_int("Enter the product amount: ")

# Calculate total
total = calculate_total(product["price"], amount) 

# Output
print(f"{product['name']}: {total}") 

