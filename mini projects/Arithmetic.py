def isArithmetic(l):
    delta = l[1] - l[0]
    for index in range(len(l) - 1):
        if not (l[index + 1] - l[index] == delta):
            return False 
    return True 
nums = input("Enter several numbers: ").split()
for i in range(len(nums)): nums[i] = int(nums[i]) 
print("Result is", isArithmetic(nums))
    