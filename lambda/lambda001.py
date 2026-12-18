exp = lambda x, y : x ** y + y ** x
x = int(input("Enter x: "))
y = int(input("Enter y: "))
print(x, "^", y, "+", y, "^", x, "=", exp(x, y)) 