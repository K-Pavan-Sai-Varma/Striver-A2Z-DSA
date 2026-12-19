# Approach: Frequency Counting using Hash Map
# Time Complexity: O(N) average
# Space Complexity: O(N)

def majorityElement(nums):
    freq = {}

    for x in nums:
        freq[x] = freq.get(x, 0) + 1

    for k, v in freq.items():
        if v > (len(nums) // 2):
            return k


nums = [-1]
print(majorityElement(nums))