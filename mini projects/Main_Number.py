# find Main number!
def count_big(a):
    count1 = 1  
 
    for i in range(0, len(a)):
        b = a.count(a[i])
       
        if b <= count1:
           continue    
        else: 
           final_adx = a[i] 
           count1 = b 
           continue
    print("Count Main number is", count1, ",", end ='\t')   
    return final_adx 
a = input("Enter several numbers: ").split()  
print("Main number is", count_big(a))      
     
        
             