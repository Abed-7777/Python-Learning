def unicodeInfo(value):
    import unicodedata 
    name = unicodedata.name(value)
    value2 = unicodedata.lookup(name)
    return('value = "%s", name = "%s", value2 = "%s"' % (value, name, value2))
s = input("Enter a string: ") 
for value in s: 
    print(unicodeInfo(value)) 
s1 = s.encode()
print("UTF-8 is", s)
s2 = s1.decode()  
print("String is", s2)      