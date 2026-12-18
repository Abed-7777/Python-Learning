class Employee:
    def __init__(self, code: int, f_name: str, l_name: str, salary: float ):
        self.code = code 
        self.f_name = f_name 
        self.l_name = l_name
        self.salary = salary 
    def call_tax(self)-> float:
        if self.salary <= 1500000: return 0
        else: return (self.salary - 1500000) * 0.1
    def call_insurance(self)-> float: 
        return self.salary * 0.07
    def pay(self)-> float:
        return self.salary - (self.call_tax() + self.call_insurance())
    def __str__(self):
        return (f"Code: {self.code}\n"
                f"First name: {self.f_name}\n"
                f"Last name: {self.l_name}\n"
                f"Salary: {self.salary:.2f}\n"
                f"Tax: {self.call_tax():.2f}\n"
                f"Insurance: {self.call_insurance():.2f}\n"
                f"Payment: {self.pay():.2f}\n")
if __name__ == "__main__":
    try:
        code = int(input("Enter code: "))
        f_name = input("Enter first name: ")
        l_name = input("Enter last name: ")
        salary = float(input("Enter salary: "))
        e = Employee(code, f_name, l_name, salary)
        print(e)
        del e
    except ValueError: 
        print("Please enter valid quantity:")
               