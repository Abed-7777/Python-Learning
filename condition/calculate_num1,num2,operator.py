def calculate(num1, num2, op = "+"):
    if op == "+":
        print(num1, "+", num2, "=", num1 + num2)
    elif op == "-": 
        print(num1, "-", num2, "=", num1 - num2)
    elif op == "*":
        print(num1, "*", num2, "=", num1 * num2)
    elif op == "/":
        print(num1, "/", num2, "=", num1 / num2)
    elif op == "%":
        print(num1, "%", num2, "=", num1 % num2)
    elif op == "**":
        print(num1, "^", num2, "=", num1 ** num2)
    else: 
        print("Operator is not valid!")
        
num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
op = str(input("Enter operator: "))   #make it string!!!
calculate(num1, num2)
calculate(num1, num2, op)                     