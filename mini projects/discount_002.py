raw_price = input("what is the eggs price? ") #ask about eggs price.
price = float(raw_price)    #for more accuracy price should be in float numbers.

massage_final_price002 = f"the eggs price is {price:.2f}" #so on ...
print(massage_final_price002)

raw_discount = input("what is the discount? ")
discount =float(raw_discount)

x =(price * (100 - discount)/100)

massage = f"the final price is {x:.2f}"
print(massage)