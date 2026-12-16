# Approach: Single Pass Traversal (Optimal)
# Time Complexity: O(N)
# Space Complexity: O(1)

def second_largest(arr):
    first_largest = arr[0]
    sec_largest = -1

    for x in range(1, len(arr)):
        if arr[x] > first_largest:
            sec_largest = first_largest
            first_largest = arr[x]

        elif sec_largest < arr[x] < first_largest:
            sec_largest = arr[x]

    return sec_largest


arr = [12, 35, 1, 10, 34, 1]
print(second_largest(arr))