nums = input("Enter number: ")
digits = [int(n) for n in str(nums)] 
print(digits) 
for n in nums.split():  
    print(int(n) * 2)  