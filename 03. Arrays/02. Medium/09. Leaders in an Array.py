# Approach: Right-to-Left Traversal
# Time Complexity: O(N)
# Space Complexity: O(N) including output space

def leaders(nums):
    n = len(nums)
    res = [nums[n - 1]]
    curr = nums[n - 1]

    for i in range(n - 2, -1, -1):
        if curr <= nums[i]:
            curr = nums[i]
            res.append(curr)

    res.reverse()
    return res


nums = [16, 17, 4, 3, 5, 2]
print(leaders(nums))