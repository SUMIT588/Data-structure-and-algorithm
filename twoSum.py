nums = [4,5,6,7,8]
target = 10

def findIndices():
    for i in range(len(nums)):
        for j in range(len(nums)):
            if nums[i] + nums[j] == target:
                print(nums[i], print(nums[j]))
                return i, j 
            # print(nums[i], nums[j])


print(findIndices())