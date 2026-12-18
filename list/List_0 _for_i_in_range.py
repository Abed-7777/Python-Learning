def move_zero(nums):
    a = [0 for i in range(nums.count(0))]
    x = [i for i in nums if i != 0]
    x.extend(a)
    return(x)
nums = input("Enter several numbers: ").split()
for i in range(0, len(nums)): 
    nums[i] = int(nums[i])
print(move_zero(nums)) 
    