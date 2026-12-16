# Approach: Optimal - Linear Traversal
# Time Complexity: O(N)
# Space Complexity: O(1)

def linearSearch(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1


nums = [10, 20, 40, 50]
target = 30

print(linearSearch(nums, target))