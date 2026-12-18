import numpy.matlib 
import numpy as np 
a = np.matlib.zeros((3,4), dtype = "i") 
for i in range(0,3): 
    for j in range(0,4):
        a[i, j] = int(input("Number: "))
print(a)         