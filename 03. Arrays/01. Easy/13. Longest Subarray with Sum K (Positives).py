# Approach: Optimal - Sliding Window
# Time Complexity: O(N)
# Space Complexity: O(1)

def longestSubarray(nums, k):
    total = 0
    count = 0
    left = 0
    prev = 0

    if k == 0:
        return 0

    for i in range(len(nums)):
        total += nums[i]
        count += 1

        while total > k:
            total -= nums[left]
            left += 1
            count -= 1

        if total == k:
            total -= nums[left]
            left += 1
            prev = prev if prev > count else count
            count -= 1

    return prev


nums = [10, 5, 2, 7, 1, 9]
k = 15
print(longestSubarray(nums, k))

nums = [1, 1, 3]
k = 3
print(longestSubarray(nums, k))

nums = [1, 2, 4, 5]
k = 9
print(longestSubarray(nums, k))

nums = [1, 2, 3]
k = 0
print(longestSubarray(nums, k))