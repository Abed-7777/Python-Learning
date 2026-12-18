from array import *
a = array('i', [])
for i in range(0, 5) :
    a.append(int(input("Enter a number: ")))
    
sum = 0
for i in a :
    sum += i
    
average = sum / 5
print("Average is ", average) 
print("Less than average is ", end ='\t')

for i in a :
    if i < average:
        print(i, end ='\t')
        
print("\nGreater than average is ", end ='\t')        
        
for i in a :
    if i > average:
        print(i, end ='\t')         

       