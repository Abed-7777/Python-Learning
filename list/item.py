shopping_list = ["apples", "bananas", "chips", "bread", "milk", "eggs"]

for item in shopping_list:
    if item == "chips":
        continue
    print(f"Don't forget to buy: {item}")  