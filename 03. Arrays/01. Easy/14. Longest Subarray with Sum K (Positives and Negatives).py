# Approach: Optimal - Prefix Sum + Hash Map
# Time Complexity: O(N) average
# Space Complexity: O(N)

def longestSubarray(nums, k):
    total = 0
    max_len = 0
    prefix_map = {0: -1}

    for i in range(len(nums)):
        total += nums[i]
        req = total - k

        if req in prefix_map:
            max_len = max(max_len, i - prefix_map[req])

        if total not in prefix_map:
            prefix_map[total] = i

    return max_len


nums = [10, 5, 2, 7, 1, -10]
k = 15
print(longestSubarray(nums, k))

nums = [2, -2, 3]
k = 3
print(longestSubarray(nums, k))

nums = [1, 1, 1, 3]
k = 3
print(longestSubarray(nums, k))

nums = [0, 0, 0]
k = 0
print(longestSubarray(nums, k))

nums = [-1, -2, -3]
k = -3
print(longestSubarray(nums, k))