def displayEven(n):
    if n <= 1:
        return
    elif n % 2 == 0 :
        print(n, end ="\t")
        displayEven(n - 2)
    else: 
        displayEven(n - 1)
n = int(input("Enter n: "))
displayEven(n)             