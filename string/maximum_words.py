def maximum(words): 
    if len(words) == 2: 
        if words[0] > words[1]:
            return words[0]
        else: 
            return words[1]
    else: 
        a = maximum(words[1:])
    if words[0] > a:
        return words[0]
    else: 
        return a
words = input("Enter a statement: ").split()
print("Maximum is ", maximum(words))              