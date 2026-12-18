count = 0

def add():
    global count 
    count = count + 1   # ❌ this errors — why? I'll explain after

add()
add()
print(count)   # want: 2
