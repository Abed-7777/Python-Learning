def isGeometric(li): 
    if len(li) <= 1:
        return True 
    # Calculate ratio:
    ratio = li[1] / li[0]
    # Check the ratio of the remaining:
    for i in range(1, len(li)):
        if li[i] / li[i - 1] != ratio:
            return False 
    return True
nums = input("Enter several numbers: ").split()
for i in range(len(nums)): nums[i] = int(nums[i])
print("Result is", isGeometric(nums))

    