def oneSpace(str):
    words = str.split()
    s = ' '.join(words)
    return s 
str = input("Enter a string: ")
str = oneSpace(str)
print("Result is: ", str) 