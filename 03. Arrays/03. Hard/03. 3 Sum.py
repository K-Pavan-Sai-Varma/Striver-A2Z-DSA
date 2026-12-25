# Approach: Sorting + Two Pointers + List Membership
# Time Complexity: O(N² * (T + 1))
# Space Complexity: O(N + T)

def threeSum_better(nums):

    res = []
    nums.sort()

    for fix in range(len(nums) - 2):
        left = fix + 1
        ryt = len(nums) - 1

        while left < ryt:
            total = nums[fix] + nums[left] + nums[ryt]

            if total == 0:
                triple = [nums[fix], nums[left], nums[ryt]]

                if triple not in res:
                    res.append(triple)

                left += 1
                ryt -= 1

            elif total > 0:
                ryt -= 1

            else:
                left += 1

    return res


# Approach: Sorting + Two Pointers + Duplicate Skipping
# Time Complexity: O(N²)
# Space Complexity: O(N + T)

def threeSum_optimal(nums):

    res = []
    nums.sort()

    for fix in range(len(nums) - 2):

        if fix > 0 and nums[fix] == nums[fix - 1]:
            continue

        left = fix + 1
        ryt = len(nums) - 1

        while left < ryt:
            total = nums[fix] + nums[left] + nums[ryt]

            if total == 0:
                res.append([nums[fix], nums[left], nums[ryt]])

                left += 1
                ryt -= 1

                while left < ryt and nums[left] == nums[left - 1]:
                    left += 1

                while left < ryt and nums[ryt] == nums[ryt + 1]:
                    ryt -= 1

            elif total > 0:
                ryt -= 1

            else:
                left += 1

    return res


nums = [-1, 0, 1, 2, -1, -4]

print(threeSum_better(nums.copy()))
print(threeSum_optimal(nums.copy()))