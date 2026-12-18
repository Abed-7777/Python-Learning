# --- Discount function ---
def calculate_discount(price:float) -> float:
    '''calculate discount based on price rule'''
    if price < 100:
       return price * 0.2
    return 20 + (price - 100) * 0.3

# --- Test ---
# no membership
assert(50 - calculate_discount(50)) == 40
assert(100 - calculate_discount(100)) == 80
assert(150 - calculate_discount(150)) == 115

# with membership
assert(40 - calculate_discount(40)) == 32
assert(80 - calculate_discount(80)) == 64
assert(115 - calculate_discount(115)) == 90.5

print('✅ All tests passed!')

# ------------------------------------------------
# Main program
# Ask about the product code
while True:
    try:
        code = int(input('Inter the product code! '))
        break
    except ValueError:
        print('please inter value code!')
        
        
# Ask about the product amount
while True:
    try:
        Product_amount = int(input('How many products are there? '))
        break
    except ValueError:
        print('please inter a valid number!')


# Ask for the price until the user inter the valid number!
while True:
    try:
        price = float(input('What is the price: '))
        break
    except ValueError:
        print('inter a valid number!')
        
final_price = price - calculate_discount(price)


# Ask about membership
while True:
    answer = input('Do you have a membership? (yes/no): ').strip().lower()
    if answer in 'yes' or 'no':
        break
    else:
        print('please inter yes or no!')
        
 
 # membership discount if applicable       
if answer == 'yes':   
   final_price -= calculate_discount(final_price)
   
# The final result
print(f'The final price after discounts: {final_price:.2f} $')


    
    

    
    

        
        
        
        
        