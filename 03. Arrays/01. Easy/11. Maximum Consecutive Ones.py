# Approach: Optimal - Linear Traversal and Counting
# Time Complexity: O(N)
# Space Complexity: O(1)

def findMaxConsecutiveOnes(nums):
    curr = 0
    prev = 0

    for i in range(len(nums)):
        if nums[i] == 1:
            curr += 1
        else:
            prev = prev if prev > curr else curr
            curr = 0

    return prev if prev > curr else curr


nums = [1, 1, 0, 1, 1, 1]
print(findMaxConsecutiveOnes(nums))

nums = [1, 1, 1, 0, 1, 0, 1]
print(findMaxConsecutiveOnes(nums))