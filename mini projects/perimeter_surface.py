# --- perimeter ---
def rectangle_p(x, y):
    p = (x + y) * 2
    return p

assert((2 +3) * 2) == 10

while True:
    try:
        x = float(input("x: "))   # width of rectangle
        y = float(input("y: "))   # length of rectangle
        break
    except ValueError:
        print("please inter a valid number!")
        
perimeter = rectangle_p(x, y)         
print(f" The Perimeter is {perimeter:.2f}")  


# --- surface --- 
def rectangle_s(x, y):
    p = x * y
    return p

assert(4 * 5) == 20

while True:
    try:
        x = float(input("x: "))   # width of rectangle
        y = float(input("y: "))   # length of rectangle
        break
    except ValueError:
        print("please inter a valid number!")
        
surface = rectangle_s(x, y)         
print(f" The Surface is {surface:.2f}")
     
  
 
          
        
         
              
        
        
        
            