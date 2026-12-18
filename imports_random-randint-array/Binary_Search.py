from array import*
def readArray(a, n):
    a = array('i', [])
    for i in range(0, n):
        a.append(int(input("Enter a number: "))) 
    return a 
def printArray(a): 
    for i in a: 
        print(i, end ="\t") 
    print()
def changeSort(a, n):
    for i in range(0, n - 1):
        for j in range(i+1, n):
            if a[i] > a[j]:
                a[i], a[j] = a[j], a[i]
    return a 
def firstIndex(a, n, value):
    for i in range(0, n-1): 
        if a[i] == value: return i 
    return -1
def lastIndex(a, n, value):
        for i in range(n-1, 0, -1): 
            if a[i] == value: return i 
        return -1 
def countValue(a, n, value):
    c = 0
    for i in range(0, n - 1):
        if a[i] == value: c = c + 1
    return c
def binarySearch(a, n, value):
    low = 0
    high = n - 1
    while low <= high:
        mid = (low + high) // 2
        if a[mid] == value :  return mid 
        elif a[mid] < value : low = mid + 1 
        else: high = mid - 1 
    return -1
def changeSort(a, n):
    for i in range(0, n -1):
        for j in range(i + 1, n):
            if a[i] > a[j]:
                a[i], a[j] = a[j], a[i]
    return a 
def main():
    a = array('i', [])
    n = int(input("Enter n: "))
    a = readArray(a, n)
    printArray(a)
    value = int(input("Enter value: "))
    index = firstIndex(a, n, value)
    if index != -1: print("First index is ", index)
    index = lastIndex(a, n, value) 
    if index != -1 : print("Last index is ", index)
    changeSort(a, n)
    printArray(a)
    index = binarySearch(a, n, value)
    if index != -1 : print("Binary search is ", index)
    print("Count value is ", countValue(a, n, value)) 
main()                          