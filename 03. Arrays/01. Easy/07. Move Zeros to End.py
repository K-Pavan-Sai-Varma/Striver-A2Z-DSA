# Approach: Optimal - Two Pointers
# Time Complexity: O(N)
# Space Complexity: O(1)

def moveZeroes(nums):
    slow = 0
    count = 0

    for fast in range(len(nums)):
        if nums[fast] == 0:
            count += 1
            continue
        else:
            nums[slow] = nums[fast]
            slow += 1

    for i in range(count):
        nums[len(nums) - 1 - i] = 0


nums = [0, 1, 0, 3, 12]
moveZeroes(nums)
print(nums)