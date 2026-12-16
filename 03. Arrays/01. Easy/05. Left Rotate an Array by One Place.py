# Approach 1: Pop and Insert
# Time Complexity: O(N)
# Space Complexity: O(1)

def leftRotate_brute(nums):
    a = nums.pop(0)
    nums.insert(len(nums), a)
    return nums


nums = [-1, -100, 3, 99]
print(leftRotate_brute(nums))


# Approach 2: Slice Assignment
# Time Complexity: O(N)
# Space Complexity: O(N)

def leftRotate_slicing(nums):
    nums[:] = nums[1:] + nums[:1]
    return nums


nums = [-1, -100, 3, 99]
print(leftRotate_slicing(nums))


# Approach 3: Optimal - Linear Shifting
# Time Complexity: O(N)
# Space Complexity: O(1)

def leftRotate_optimal(nums):
    temp = nums[0]

    for i in range(1, len(nums)):
        nums[i - 1] = nums[i]

    nums[-1] = temp
    return nums


nums = [-1, -100, 3, 99]
print(leftRotate_optimal(nums))