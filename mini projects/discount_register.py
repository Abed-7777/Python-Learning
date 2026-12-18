while True:    #asking the price ring
    try:
        price = float(input('Price: '))
        break
    except ValueError:
        print('please inter a valid quantity!')
        
while True:      #primary discounting
      if price > 100:
            discount_price = 100 * 0.8 + (price - 100) * 0.7
            print(f'\nThe primary price is {discount_price:.2f} $')
            break
      if price <= 100:
             discount_price = price * 0.8
             print(f'\nThe primary price is {discount_price:.2f} $') 
             break
               
        
while True:           #membership ring
        query = str(input('Do you have a membership? '))
        if query.lower() in ('yes' , 'no'):
          break
        else:
         print(f'please just inter YES or NO!')
         
while True:       #yes and no ring
      if query.lower() == 'no':
        print(f'The final price {discount_price: .2f} $')
        break
        
      if query.lower() == 'yes':
         if discount_price > 100:
            discount_price_mem = 100 * 0.8 + (discount_price - 100) * 0.7
            print(f'The final price is {discount_price_mem:.2f} $')
            break
         if discount_price <= 100:
           discount_price_mem = discount_price * 0.8
           print(f'The final price {discount_price_mem: .2f} $')
           break


               
        
        



        