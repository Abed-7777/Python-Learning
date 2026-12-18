def sum(*s):
    sum1 = 0
    for i in range(0, len(s)):
        print(s[i], end = "\t")
        sum1 = sum1 + s[i]
    return sum1
print("Sum is", sum())
print("Sum is", sum(1, 3, 5, 7, 9))
print("Sum is", sum(2, 4, 6, 8))
print("Sum is", sum(1, 2, 3, 4, 5, 6, 7, 8, 9))     