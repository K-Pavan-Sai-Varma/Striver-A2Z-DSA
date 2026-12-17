# Approach: Set and Sorting
# Time Complexity: O(N + M + K log K)
# Space Complexity: O(K)

def findUnion(arr1, arr2):
    seen = set()

    for x in arr1:
        seen.add(x)

    for y in arr2:
        seen.add(y)

    return sorted(seen)


arr1 = [1, 2, 3, 4, 5]
arr2 = [2, 3, 4, 4, 5, 6]

print(findUnion(arr1, arr2))