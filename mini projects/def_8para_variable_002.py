def print1(*para):
    print(*para)
print1("-----")
print1('1', '2', '3', '4', '5')
for i in range(1, 6):
    print1("\n", '*' *i)
print1(1, "is one", 2, "is two")         