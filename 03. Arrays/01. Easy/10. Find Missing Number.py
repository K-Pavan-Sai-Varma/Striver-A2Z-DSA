# Approach: Optimal - Summation Formula
# Time Complexity: O(N)
# Space Complexity: O(1)

def missingNumber(nums):
    n = len(nums)
    actual = (n * (n + 1)) // 2
    origin = 0

    for i in range(len(nums)):
        origin += nums[i]

    return actual - origin


nums = [3, 0, 1]
print(missingNumber(nums))

nums = [0, 1]
print(missingNumber(nums))

nums = [1, 2, 3, 4]
print(missingNumber(nums))