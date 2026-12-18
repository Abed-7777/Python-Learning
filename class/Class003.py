import math
class Circle:
    def __init__(self, radius: float): 
        self.radius = radius 
    def area(self) -> float:
        return math.pi * self.radius ** 2 
    def perimeter(self) -> float: 
        return 2 * math.pi * self.radius 
    def __str__(self): 
        return (f"Circle (r = {self.radius})\n"
                f"Area: {self.area():.2f}\n"
                f"perimeter: {self.perimeter():.2f}\n")
if __name__ == "__main__":        
    try:
        r = float(input("Enter radius: "))
        c = Circle(r)
        print(c)
    except ValueError: 
        print("Please enter valid number")
                        
            