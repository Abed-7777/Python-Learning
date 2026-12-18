nums = [1, 2, 3, 4, 5, 6]

even = list(filter(lambda n: n % 2 == 0, nums))
under_5 = list(filter(lambda n: n < 5, nums))

print(even)
print(under_5) 