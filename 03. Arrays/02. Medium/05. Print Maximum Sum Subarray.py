# Approach: Kadane's Algorithm with Index Tracking
# Time Complexity: O(N)
# Space Complexity: O(1) Auxiliary, O(K) Output

def printMaxSubArray(nums):
    curr = 0
    msum = nums[0]
    curr_index = 0
    ans_start = 0
    ans_end = 0

    for x in range(len(nums)):
        curr += nums[x]

        if msum < curr:
            msum = curr
            ans_start = curr_index
            ans_end = x

        if curr < 0:
            curr = 0
            curr_index = x + 1

    return nums[ans_start:ans_end + 1]


nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print(printMaxSubArray(nums))

nums = [-8, -3, -6, -2]
print(printMaxSubArray(nums))

nums = [4, 2, -10, 1]
print(printMaxSubArray(nums))

nums = [-10, 1, 2, 3]
print(printMaxSubArray(nums))