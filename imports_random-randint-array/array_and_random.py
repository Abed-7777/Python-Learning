from array import *
import random
def createRandom(n):
    a = array('i', [])
    for i in range(0, n):
        a.append(random.randint(-20, 20))
    return a
def printArray(a):
    for i in a: 
        print(i, end ='\t')   
    print()     

def findMax(a, n): 
    max = a[0]
    lMax = 0
    for i in range(1, n):
        if a[i] > max:
            max = a[i]
            lMax = i 
    return max, lMax 
def findSecondMin(a, n):
    if a[0] < a[1] :
        min1 = a[0]
        min2 = a[1]
        lMin1 = 0
        lMin2 = 1
    else: 
        min1 = a[1]
        min2 = a[0]
        lMin1 = 1
        lMin2 = 0
    for i in range(2, n):
        if a[i] < min1: 
            min2 = min1
            lMin2 = lMin1
            min1 = a[i]
            lMin1 = i    
        elif a[i] < min2:
            min2 = a[i]
            lMin2 = i
    return min2, lMin2 
def main():
   
    n = int(input("Enter n: ")) 
    a = createRandom(n) 
    print("original array") 
    printArray(a) 
    max, lMax = findMax(a, n) 
    print("Max is", max, "Location max is", lMax) 
    min2, lMin2 = findSecondMin(a, n)
    print("Second min is", min2, "Location second min", lMin2)
    a.reverse()
    print("Reverse array")
    printArray(a) 
main()     
                                