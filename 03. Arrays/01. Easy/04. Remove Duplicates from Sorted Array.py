# Approach 1: Brute Force - Deletion
# Time Complexity: O(N^2)
# Space Complexity: O(1)

def removeDuplicates_brute(nums):
    x = 0
    s = len(nums)

    while x < len(nums) - 1:
        if nums[x] == nums[x + 1]:
            nums.pop(x + 1)
            s -= 1
        else:
            x += 1

    return s


# Approach 2: Optimal - Two Pointers
# Time Complexity: O(N)
# Space Complexity: O(1)

def removeDuplicates_optimal(nums):
    left = 0
    count = 1

    for right in range(1, len(nums)):
        if nums[left] == nums[right]:
            continue
        else:
            left += 1
            count += 1
            nums[left] = nums[right]

    return count


nums = [1, 2, 2, 3]
print(removeDuplicates_brute(nums))

nums = [1, 2, 2, 3]
print(removeDuplicates_optimal(nums))