# Approach: Counting and In-place Placement
# Time Complexity: O(N)
# Space Complexity: O(1)

def sortColors(nums):
    count_1 = 0
    count_2 = 0
    left = 0

    for right in range(len(nums)):
        if nums[right] == 0:
            nums[left] = nums[right]
            left += 1
        elif nums[right] == 1:
            count_1 += 1
        else:
            count_2 += 1

    count = left

    for x in range(count_1):
        nums[left + x] = 1
        count += 1

    for x in range(count_2):
        nums[count + x] = 2


nums = [2, 0, 2, 1, 1, 0]
sortColors(nums)
print(nums)