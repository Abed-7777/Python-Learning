# the total price function
def calculate_price(number_product, price):
    total_price = price * number_product
    return total_price

# ask the number of product
while True:
    try:
        number_product = int(input("How many product? "))
        break
    except ValueError:
        print("please inter a valid number!")
        
        
#  each product price
while True:
    try:
        price = float(input("what is the price of each product? "))
        break
    except ValueError:
        print("please inter a valid number!")
           
print(f"the final price is {calculate_price(number_product, price):.2f}")
print(f"the number of products is {number_product}")        
        
        

                 