raw_price = input("what is the eggs price? ")
price = float(raw_price)

massage_final_price002 = f"the eggs price is {price:.2f}"
print(massage_final_price002)

raw_discount = input("what is the discount? ")
discount =float(raw_discount)
y = 100 - discount
x =(price * y/100)

massage = f"the final price is {x:.2f}"
print(massage)