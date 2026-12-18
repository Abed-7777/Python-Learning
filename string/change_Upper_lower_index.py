def Change(str): 
    s = ""
    i = 0
    for ch in str: 
        if i % 2 == 0: 
            s += ch.upper()
            i += 1
        elif i % 2 == 1:
            s += ch.lower()
            i += 1 
        else: 
            s += ch 
    return s 
str = str(input("Enter a string: "))
str = Change(str)
print("Result is: ", str)                