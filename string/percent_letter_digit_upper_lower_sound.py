def countDigit(str): 
    count = 0
    for ch in str: 
        if ch.isdigit() == True: 
            count += 1
    return count 
def countLetter(str): 
    count = 0
    for ch in str: 
        if ch.isalpha() == True: 
            count += 1 
    return count 
def countLower(str): 
    count = 0
    for ch in str: 
        if ch.islower() == True:
            count += 1
    return count 
def countUpper(str): 
    count = 0
    for ch in str: 
        if ch.isupper() == True:
            count += 1
    return count 
def countSound(str):
    s = "aAeEiIoOuU"
    count = 0
    for ch in str:
        if ch in s: 
            count += 1
    return count
# Enter a string:
str = str(input("Enter a string: "))
# Length of string:
lenStr = len(str)
#prints:
print("Digit is %.3f" %(countDigit(str) / lenStr * 100)) 
print("Letter is %.3f" %(countLetter(str) / lenStr * 100))    
print("Lower is %.3f" %(countLower(str) / lenStr * 100)) 
print("Upper is %.3f" %(countUpper(str) / lenStr * 100))
print("Sound char is %.3f" %(countSound(str) / lenStr * 100))                                      