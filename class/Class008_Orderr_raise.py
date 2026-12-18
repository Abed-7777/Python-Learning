class Order:
    def __init__(self, items):
        self.__items = []
        self.__total = 0.0
        
    def add_item(self, name: str, price: float):
        if price < 0:
             raise ValueError("The prize should be Positive")  # raise: باعث می شود که برنامه خطا داده و قطع شود
        else:
            self.__items.append({"name": name, "price": price})  
            self.__total += price 
    def __str__(self):
        items_str = "\n".join(f"{i["name"]}: $ {i["price"]}" for i in self.__items)
        return f" The Order 🗒: \n{items_str}, \nSum: {self.__total:.2f}" 

order = Order([])
order.add_item("Burger", 8.5)
order.add_item("Soda", 2.5)
print(order)       