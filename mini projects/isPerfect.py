def sum(n):
   s = 0
   for i in range(1, n):
       if (n % i == 0):
           s += i 
   return s
          
def isPerfect(n):
    return(n == sum(n)) 
n = int(input("Enter n: "))
if isPerfect(n) == True:
    print("Yes")
    
else: 
    print("No")                   