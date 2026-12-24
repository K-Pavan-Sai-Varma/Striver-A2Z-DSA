# Approach: Prefix Sum + Hash Map
# Time Complexity: O(N)
# Space Complexity: O(N)

def maxLen(nums):

    total = 0
    max_len = 0
    prefix_map = {0: -1}

    for i in range(len(nums)):
        total += nums[i]

        if total in prefix_map:
            max_len = max(max_len, i - prefix_map[total])

        if total not in prefix_map:
            prefix_map[total] = i

    return max_len


nums = [15, -2, 2, -8, 1, 7, 10, 23]

res = maxLen(nums)
print(res)