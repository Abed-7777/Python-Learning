import numpy.matlib 
import random 
import numpy as np 
def createRandom(arr, n, m):
    for i in range(0, n): 
        for j in range(0, m): 
            arr[i,j] = random.randint(0, 99) 
    return arr 
def printArray(arr, n, m): 
    for i in range(0, n):
        for j in range(0, m): 
            print(arr[i,j], end ='\t') 
        print()
def printArray1(arr, n, m): 
    for i in range(0, n): 
        for j in range(0, m):
            if i == j: print(arr[i, j], end ='\t')
            else: print(end='\t')
        print()
def printArray2(arr, n, m):
    for i in range(0, n):
        for j in range(0, m): 
            if i + j == m - 1: print(arr[i, j], end ='\t')
            else: print(end='\t')
        print()
def printArray3(arr, n, m):
    for i in range(0, n): 
        for j in range(0, m):
            if i < j: print(arr[i, j], end ='\t')  
            else: print(end ='\t')
        print()
def printArray4(arr, n, m): 
    for i in range(0, n):
        for j in range(0, m): 
            if i > j: print(arr[i, j], end ='\t')
            else: print(end ='\t')
        print()
def main():
    n = m = 3 
    a = np.matlib.empty((n, m), dtype = 'i')
    a = createRandom(a, n, m) 
    printArray(a, n, m)
    print("====================================")
    printArray1(a, n, m)
    print("====================================")
    printArray2(a, n, m)
    print("====================================")
    printArray3(a, n, m)
    print("====================================")
    printArray4(a, n, m)
    print("====================================")
main()                                                               