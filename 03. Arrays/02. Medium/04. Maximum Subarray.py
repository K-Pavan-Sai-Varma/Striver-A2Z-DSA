# Approach: Kadane's Algorithm
# Time Complexity: O(N)
# Space Complexity: O(1)

def maxSubArray(nums):
    curr = 0
    msum = nums[0]

    for x in range(len(nums)):
        curr += nums[x]

        if msum < curr:
            msum = curr

        if curr < 0:
            curr = 0

    return msum


nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print(maxSubArray(nums))

nums = [-8, -3, -6, -2]
print(maxSubArray(nums))

nums = [1, 2, 3, 4, 5]
print(maxSubArray(nums))

nums = [1, 2, -10, 4, 5]
print(maxSubArray(nums))

nums = [-5]
print(maxSubArray(nums))

nums = [0, 0, 0]
print(maxSubArray(nums))