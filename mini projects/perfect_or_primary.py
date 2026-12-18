def sumDivided(n):
    s = 0
    for i in range(1, n):
        if n % i == 0:
            s += i
    return s 
def isPrimary(n):
    return sumDivided(n) == 1
def isPerfect(n):
    return sumDivided(n) == n
x = int(input("Enter a number: "))
if isPrimary(x):
    print("Yes Primary")
else: 
    print("No Primary")
if isPerfect(x):
    print("Yes perfect")
else: 
    print("No Perfect")                     