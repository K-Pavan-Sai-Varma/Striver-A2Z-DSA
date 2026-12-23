# Approach: Prefix Sum + Hash Map
# Time Complexity: O(N)
# Space Complexity: O(N)

def subarraySum(nums, k):

    total = 0
    count = 0
    prefix = {0: 1}

    for i in range(len(nums)):
        total += nums[i]
        req = total - k

        if req in prefix:
            count += prefix[req]

        prefix[total] = prefix.get(total, 0) + 1

    return count


nums = [3, 4, 7, 2, -3, 1, 4, 2]
k = 7
res = subarraySum(nums, k)
print(res)