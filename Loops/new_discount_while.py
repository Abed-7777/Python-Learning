while True:
      try:
          price = float(input('The price: '))
          massage_price = f'The price is {price:.2f} $'
          print(massage_price)
          break
      except ValueError:
          print('please inter a valid quantity!')
          
while True:
    try:
        discount = float(input('discount: '))
        break
    except ValueError:
        print('please inter a valid quantity!')
        
final_price = price * (100 - discount)/100
print(f'the final price is {final_price:.2f} $')
