# return = statement used to end a function
#          and send a result back to the caller
def add(x, y):
   return x + y
x = 1
y = 2
z = add(x, y)

def subtract(x, y):
    z = x - y
    return z

def multiply(x, y):
    z = x * y
    return z

def divide(x, y): 
    z = x / y
    return z

print(x, "+", y, "=", z) 
print(subtract(1, 2))
print(multiply(1, 2))
print(divide(1, 2))