# Approach 1: Slice Assignment
# Time Complexity: O(N)
# Space Complexity: O(N)

def leftRotate_slicing(nums, d):
    d = d % len(nums)
    nums[:] = nums[d:] + nums[:d]
    return nums


nums = [1, 2, 3, 4, 5]
d = 2
print(leftRotate_slicing(nums, d))


# Approach 2: Optimal - Reversal Algorithm
# Time Complexity: O(N)
# Space Complexity: O(1)

def leftRotate_optimal(nums, d):
    d = d % len(nums)

    slow = 0
    for fast in range(d - 1, -1, -1):
        if slow >= fast:
            break
        nums[slow], nums[fast] = nums[fast], nums[slow]
        slow += 1

    slow = d
    for fast in range(len(nums) - 1, d - 1, -1):
        if slow >= fast:
            break
        nums[slow], nums[fast] = nums[fast], nums[slow]
        slow += 1

    nums.reverse()
    return nums


nums = [1, 2, 3, 4, 5]
d = 2
print(leftRotate_optimal(nums, d))