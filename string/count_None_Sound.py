def countNonSound(str): 
    s = "aAeEiIoOuU"
    count = 0
    for ch in str: 
        if ch not in s: 
            count += 1
    return count 
str = str(input("Enter a string: "))
print("Result is: ", countNonSound(str))          