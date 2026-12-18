def isAsc(n):
    r1 = n % 10
    n = n // 10
    while n > 0:
        r2 = n % 10
        if (r1 < r2):
            return False 
        r1 = r2
        n = n // 10 
    return True
def isDesc(n):
    r1 = n % 10
    n = n // 10
    while n > 0:
        r2 = n % 10
        if ( r1 > r2):
            return False 
        r1 = r2 
        n = n // 10 
    return True
n = int(input("Enter n: "))
if isAsc(n) == True:
    print("Ascending")
elif isDesc(n) == True:
    print("Descending")
else: 
    print("Not sorted")               