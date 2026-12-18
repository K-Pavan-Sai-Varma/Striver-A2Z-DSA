# Approach: Optimal - Hash Map
# Time Complexity: O(N) average
# Space Complexity: O(N)

def twoSum(nums, target):
    seen = {}
    for x in range(len(nums)):
        need = target - nums[x]
        if need in seen:
            return [seen[need], x]
        seen[nums[x]] = x


nums = [2, 7, 11, 15]
target = 9
print(twoSum(nums, target))