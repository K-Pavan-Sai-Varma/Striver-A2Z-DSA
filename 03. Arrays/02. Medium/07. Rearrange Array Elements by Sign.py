# Approach: Separate Arrays + List Insertion
# Time Complexity: O(N²)
# Space Complexity: O(N)

def rearrangeArrayBrute(nums):
    p = []
    n = []

    for i in range(len(nums)):
        if nums[i] >= 0:
            p.append(nums[i])
        else:
            n.append(nums[i])

    for i in range(len(n)):
        p.insert(i + 1 + i, n[i])

    return p


nums = [3, 1, -2, -5, 2, -4]
print(rearrangeArrayBrute(nums))


# Approach: Two Pointers + Index Placement
# Time Complexity: O(N)
# Space Complexity: O(N)

def rearrangeArray(nums):
    res = [0] * len(nums)
    pos = 0
    neg = 1

    for i in range(len(nums)):
        if nums[i] >= 0:
            res[pos] = nums[i]
            pos += 2
        else:
            res[neg] = nums[i]
            neg += 2

    return res


nums = [3, 1, -2, -5, 2, -4]
print(rearrangeArray(nums))