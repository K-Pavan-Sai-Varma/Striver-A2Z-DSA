# Approach: Hash Map - Frequency Counting
# Time Complexity: O(N) average
# Space Complexity: O(N)

def singleNumber(nums):
    freq = {}

    for x in nums:
        freq[x] = freq.get(x, 0) + 1

    return min(freq, key=freq.get)


nums = [4, 1, 2, 1, 2]
print(singleNumber(nums))

nums = [-1, 1, -1, 1, 0]
print(singleNumber(nums))

nums = [1]
print(singleNumber(nums))