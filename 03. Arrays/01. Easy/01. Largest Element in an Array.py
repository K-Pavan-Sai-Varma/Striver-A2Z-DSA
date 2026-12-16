# ==================== Approach 1 ====================
# Linear Traversal (Without Built-in Function)
# Time Complexity: O(N)
# Space Complexity: O(1)

def largest_element(arr):
    maximum = arr[0]

    for x in range(1, len(arr)):
        if arr[x] > maximum:
            maximum = arr[x]

    return maximum


arr = [8, 10, 5, 7, 9]
print(largest_element(arr))


# ==================== Approach 2 ====================
# Using Built-in Function (max)
# Time Complexity: O(N)
# Space Complexity: O(1)

def largest_element(arr):
    maximum = max(arr)
    return maximum


arr = [8, 10, 12, 7, 9]
print(largest_element(arr))