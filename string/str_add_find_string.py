s = str(input("Enter a string: "))
s = "Hello" + s 
n = int(input("Enter n: "))
if n < len(s): 
    print(s[n])
s1 = str(input("Enter a string for search: "))
if s1 in s: 
    print("Yes")
else: 
    print("No")
for i in range(1,6):
    n = int(input("Enter n: "))
    m = int(input("Enter m: "))
    print(s[n:m])             