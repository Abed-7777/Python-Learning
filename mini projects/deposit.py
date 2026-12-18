balance = 100.50

while True:
       try:
           num = float(input('Deposit: '))
           break
       except ValueError:
           print('Must be a valid quantity!')
           
balance += num
print(f'Balance: {balance:.2f}')
