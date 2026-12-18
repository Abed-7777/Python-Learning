def pow(x, n):
    p = 1
    for i in range(1, n + 1):
        p = p * x
    return p
def fact(n):
    f = 1
    for i in range(1, n + 1):
        f = f * i
    return f
def menu():
    print(" " * 16, "1: Calculate one")
    print(" " * 16, "2: Calculate two")
    print(" " * 16, "3: Calculate three")
    print(" " * 16, "4: Exit")
    se1 = int(input(" " * 8 + "Select 1 to 4:"))
    return se1
def sum1(x, n):
    sum = 0
    for i in range(1, n + 1, 1):
        sum = sum +(pow(x, i) * pow(i, x)) * pow(x, n) / (fact(x) * fact(n) * fact(n + 2))
        sum = sum * pow(x, n) * pow(n, 5) * pow(n, x + 2) / (fact(x) * fact(n) * fact(x + n))
    return sum
def sum2(x, n):
        sum = 0
        sign = 1
        for i in range(1, n + 1, 2): 
            sum = sum + pow(x, i) / fact(i) * sign 
            sign = - sign
        return sum
def sum3(x, n):
    sum = 0
    for i in range(1, n + 1, 2):
        sum = sum + (pow(x, i) * pow(i, x)) * pow(n, x) / (fact(x + i) + fact(n + x))
        sum = sum * ( pow(pow(x, n), 3) * pow(n, x + 3)) / (fact(n) + fact(x + n + 2))
    return sum
sum = 0
while 1:
    sel = menu()
    if sel == 4:
        break
    x = int(input("Enter x: "))
    n = int(input("Enter n: "))
    if sel == 1:
        sum = sum1(x, n)
    elif sel == 2:
        sum = sum2(x, n)
    elif sel == 3:
        sum = sum3(x, n)
    print(" " * 8, "Sum is", sum)
    print("------------------------------------------------------")             
        
            