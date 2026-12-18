def discount(x):
    if x < 100:
        return x * .8
    return 100 * .8 + (x - 100) * .7

d1 = discount(120)
d2 = discount(80)

print(d1)
print(d2)


