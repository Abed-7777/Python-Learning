def pow(b, p):
    pow1 = 1.0
    for i in range(0, p):
        pow1 = pow1 * b
    return pow1
x = int(input("Enter x: "))
n = int(input("Enter n: "))
print(pow(x, n))
print(pow(b = x, p = n))
print(pow(p = n, b = x))     