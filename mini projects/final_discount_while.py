while True:
    try:
        raw_price = input("What is the eggs price? ")
        price = float(raw_price)
        price_massage = f"The eggs price is {price:.2f}."
        print(price_massage)
        break #if convertion to floats was correct get out of the ring.
    except ValueError:
        print("please inter a number!")
while True:
    try:
        raw_discount = input("What is the discount? ")
        discount = float(raw_discount)
        act_discount = price * (100 - discount) / 100
        final_price_massage = f"The eggs price is {act_discount:.2f}"
        print(final_price_massage)
        break #if convertion to floats was correct get out of the ring.
    except ValueError:
        print("please inter a number!")