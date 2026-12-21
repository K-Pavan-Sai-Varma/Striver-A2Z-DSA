# Approach: Exchange Sort and Linear Traversal
# Time Complexity: O(N²)
# Space Complexity: O(1)

def longestConsecutive(nums):
    if len(nums) == 0:
        return 0

    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] > nums[j]:
                nums[i], nums[j] = nums[j], nums[i]

    count = 0
    prev = 0

    for i in range(len(nums) - 1):
        if nums[i] - nums[i + 1] == -1:
            count += 1
            prev = prev if prev > count else count
        elif nums[i] - nums[i + 1] == 0:
            continue
        else:
            count = 0

    return prev + 1


nums = [100, 4, 200, 1, 3, 2]
print(longestConsecutive(nums))


# Approach: Built-in Sorting and Linear Traversal
# Time Complexity: O(N log N)
# Space Complexity: O(N)

def longestConsecutiveBetter(nums):
    if len(nums) == 0:
        return 0

    nums.sort()
    count = 0
    prev = 0

    for i in range(len(nums) - 1):
        if nums[i] - nums[i + 1] == -1:
            count += 1
            prev = prev if prev > count else count
        elif nums[i] - nums[i + 1] == 0:
            continue
        else:
            count = 0

    return prev + 1


nums = [100, 4, 200, 1, 3, 2]
print(longestConsecutiveBetter(nums))


# Approach: Hashing and Sequence Starting Point Detection
# Time Complexity: O(N) expected
# Space Complexity: O(N)

def longestConsecutiveOptimal(nums):
    if len(nums) == 0:
        return 0

    count, prev = 0, 0
    seen = set(nums)

    for x in seen:
        count = 0

        if x - 1 not in seen:
            while x + 1 in seen:
                count += 1
                x += 1

        prev = prev if prev > count else count

    return prev + 1


nums = [100, 4, 200, 1, 3, 2]
print(longestConsecutiveOptimal(nums))