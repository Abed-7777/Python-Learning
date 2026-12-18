def swap(x, y):
    x, y = y, x
    return(x, y)
def sort(x, y, z):
    if x > y:
        x, y = swap(x, y)
    if x > z:
        x, z = swap(x, z)
    if y > z:
        y, z = swap(y, z)
    return(x, y, z)
x = int(input("Enter x: "))
y = int(input("Enter y: "))
z = int(input("Enter z: "))
x, y, z = sort(x, y, z)
print("Sorted numbers are", x, ",", y, ",", z)              