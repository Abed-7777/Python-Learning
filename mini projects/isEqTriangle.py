def isTriangle(a, b, c):
    return a + b > c and a + c > b and b + c > a
def isEqTriangle(a, b, c):
    return a == b or a == c or b == c
count = 0
for a in range(1, 10):
    for b in range(1, 10):
        for c in range(1, 10):
            if isTriangle(a, b, c) == True and isEqTriangle(a, b, c) == True:
                count = count + 1
                print("(",a,", ",b,", ",c,")", end ="\t")
print("Count is: ", count)                 