name = input("Enter a name: ")
result = ""
value = 0 
for i in range(0, len(name)): 
    letter = name[i] 
    if not ('a' <= letter <= 'z' or 'A' <= letter <= 'Z'):
        continue 
    else: 
        value += ord(letter.lower()) - 96 
        if i != len(name) -1: 
            result += str(ord(letter.lower()) - 96) + " + "
        else: 
            result += str(ord(letter.lower()) - 96) + " = " 
print(result, " " , value)                 