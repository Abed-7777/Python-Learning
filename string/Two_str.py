def lower(s): 
    s1 = ""
    for ch in s: 
        if 'A' <= ch <= 'Z': 
            s1 = s1 + chr(ord(ch) + 32)
        else: 
            s1 += ch    
    return s1        
def upper(s): 
    s1 = ""
    for ch in s: 
        if 'a' <= ch <= 'z':
            s1 = s1 + chr(ord(ch) - 32)
        else: 
            s1 += ch     
    return s1 
def strCpy(s): 
    s1 = "" 
    for ch in s: 
        s1 += ch 
    return s1        
def strLen(s): 
    count = 0 
    for ch in s: 
        count += 1 
    return count 
def isDigits(s): 
    for ch in s: 
        if not ('0' <= ch <= '9'): return False 
    return True 
def isAlphas(s):
    for ch in s: 
        if not ('a' <= ch <= 'z' or 'A' <= ch <= 'Z'):
            return False 
    return True 
def right(s, n): 
    return s[-n:]
def left(s, n): 
    return s[:n] 
def substr(s, i, n): 
    return s[i - 1 : n + 1]
def insert(s, i, s1): 
    return s[:i] + s1 + s[i:] 
def join(*s):
    s1 = ''
    for i in range(0, len(s)): s1 + s[i] + " "
    return s1 
def convertToNumbers(s): 
    n = 0
    if isDigits(s) == False: return "Error"
    l = len(s) - 1
    for ch in s:
        n = n + (ord(ch) - 48) * ( 10 ** l) 
        l -= 1
    return n 
s1 = str(input("Enter  string1: "))
s2 = str(input("Enter string2: "))
print("Lower (",s1,") is ", lower(s1))
print("Upper (",s1,") is ", upper(s1))
print("Len (",s1,") is ", strLen(s1))
print("Len (",s2,") is ", strLen(s2))
s3 = strCpy(s1)
print("Copy (",s1,") is ", s3)
print("Is all digits (",s2,") is ", isDigits(s2))
print("Is all Alphas (",s1,") is ", isAlphas(s1))
n = int(input("Enter n: "))
print("Right (",s1,") is ", right(s1, n))
print("Left (",s2,") is ", left(s2, n))  
i = int(input("Enter i: "))
print("Substr is ", substr(s1, i, n))
print("Insert is ", insert(s1, i, s2))
print("Join is ", join(s1, s2, s1, s2))
print("Number is ", convertToNumbers(s2))                       