# Approach: Greedy + Running Minimum
# Time Complexity: O(N)
# Space Complexity: O(1)

def maxProfit(nums):
    min_number = nums[0]
    max_profit = 0

    for i in range(1, len(nums)):
        if nums[i] < min_number:
            min_number = nums[i]
        elif nums[i] > min_number:
            curr = nums[i] - min_number
            max_profit = max_profit if max_profit > curr else curr

    return max_profit


prices = [7, 1, 5, 3, 6, 4]
print(maxProfit(prices))