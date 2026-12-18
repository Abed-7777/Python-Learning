def readSet(A):
    while 1:
        n = int(input("Enter an element (-999 is for exit!): "))
        if n == -999:
            break 
        A.add(n)
    return A 
A = set()
B = set()
print("------------------ Input A -----------------")
A = readSet(A) 
print("------------------ Input B -----------------")
B = readSet(B)
print("A is ", A)
print("B is ", B)
print("A union B is ", A | B)
print("A intersection B is ", A & B)
print("A difference B is ", A - B)
print("B difference A is ", B - A)
print("A symmetric difference B is ", A ^ B)
            