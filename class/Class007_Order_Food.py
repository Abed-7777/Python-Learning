class Order:
    # --- 1. c
    # Class Variable ---
    tax_rate = 0.09                   # 9% for tax 
    
    # --- 2. __init__ (class initiator) ---
    def __init__(self, items, table_no):
        """items: (price, food name) 
        table_no: table number
        """
        self.items = items 
        self.table_no = table_no 
        self.status = "Pending"            # default status 
    # --- Instance Method (متد نمونه) ---
    def calculate_total(self): 
        total = 0
        for name, price in self.items:
            total += price 
        return total 
    def calculate_final(self):
        subtotal = self.calculate_total()
        tax = subtotal * Order.tax_rate 
        return subtotal + tax
    
    def display(self):
        print(f"\n --- Table number: {self.table_no} ---")
        for name, price in self.items:
            print(f"{name}: $ {price:.2f}")
        print(f"Sum: $ {self.calculate_final():.2f}")
        print(f"Status: {self.status}")
    # --- Class Method (متد کلاس) ---
    @classmethod
    def from_combo(cls, table_no, size):
        """cls -> self class Order (not an instance)"""
        if size == "small":
            items = [("Burger", 8), ("Soda", 2)]
        elif size == "large":
            items = [("Burger", 12), ("Fries", 5), ("Soda", 3), ("Ice Cream", 4)]
        else: 
            items = [("Burger", 10), ("Fries", 4), ("Soda", 3)]
        return cls(items, table_no)
    
    @classmethod
    def from_dict(cls, data):
        return cls(data["items"], data["table"])
    # --- 5. Static Method (متد استاتیک)
    @staticmethod 
    def validate_table(table_no):
        return 1 <= table_no <= 50
    @staticmethod 
    def format_currency(amount):
        return f"$ {amount: .2f}"
    # ===== Static Method - Before initiate the instance =====
print(Order.validate_table(5))          # True      
print(Order.validate_table(99))         # False 
    
# ===== Class Method - Before initiate __init__ =====
order1 = Order.from_combo(7, "large")
    
# ===== instance Method =====
order1.display() 
    
# Burger: $ 12.00
# Fries: $ 5.00
# Soda: $ 3.00
# Ice Cream: $ 4.00
    
order2 = Order([("Pizza", 15), ("salade", 7)], 12)
order2.status = "Preparing"
order2.display()
    
     
# ===== Class Method with dictionary =====
data = {"items": [("Coffee", 3), ("Cake", 5)], "table": 3}
order3 = Order.from_dict(data) 
order3.display()
    
# ===== For format static method =====
print("=" * 60)
print(Order.format_currency(25.5))    # $ 25.50
    