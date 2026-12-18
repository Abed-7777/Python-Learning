# Ask for the price until the user enters a valid number
while True:
    try:
        price = float(input("Enter the price: "))
        break
    except ValueError:
        print("Please enter a valid number!")

# Base discount calculation
if price < 100:
    base_discount = price * 0.2
else:
    base_discount = 20 + (price - 100) * 0.3

final_price = price - base_discount

# Ask about membership
while True:
    answer = input("Do you have a membership? (yes/no): ").strip().lower()
    if answer in ("yes", "no"):
        break
    else:
        print("Please enter YES or NO!")

# Membership discount if applicable
membership_discount = 0
if answer == "yes":
    if final_price < 100:
        membership_discount = final_price * 0.2
    else:
        membership_discount = 20 + (final_price - 100) * 0.3

final_price -= membership_discount

# Show result
print(f"Final price after discounts: {final_price:.2f}")


# tests with no membership
# 50 -> 40
# 100 -> 80
# 150 -> 115

# tests with membership
# 50 -> 32
# 100 -> 64
# 150 -> 90.50