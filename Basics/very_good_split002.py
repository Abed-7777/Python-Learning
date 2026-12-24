nums = input("Enter number: ")        # 123 ; without any spaces between the digits
digits = [int(n) for n in str(nums)]  
print(digits)                         # ['1', '2', '3']
for n in nums.split():                
    print(int(n) * 2)                 # 246
