def countLenN(str, n): 
    count = 0
    words = str.split()
    for word in words: 
        if len(word) == n: 
            count += 1
    return count         
str = str(input("Enter a string: "))
n = int(input("Enter n: "))
print("Result is: ", countLenN(str, n))        