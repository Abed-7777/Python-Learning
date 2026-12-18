a = (input("Enter string: "))

c = ', '.join(a) 
v = c.split(',') 
for i in range(len(v)): v[i] = int(v[i]) 
print(c) 
