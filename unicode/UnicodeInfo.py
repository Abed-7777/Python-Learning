def unicodeInfo(value):
    import unicodedata
    name = unicodedata.name(value)
    value2 = unicodedata.lookup(name)
    return('value = "%s", name = "%s", value2 = "%s"' %(value, name, value2)) 

print(unicodeInfo('A'))
print(unicodeInfo('ش'))
print(unicodeInfo('#')) 
