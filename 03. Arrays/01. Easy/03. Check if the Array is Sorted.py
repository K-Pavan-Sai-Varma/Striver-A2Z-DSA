# Approach: Adjacent Element Comparison
# Time Complexity: O(N)
# Space Complexity: O(1)

def is_sorted(arr):
    is_sorted = True
    for x in range(len(arr)-1):
        if arr[x]<=arr[x+1]:
            continue
        else:
            is_sorted = False
            break
    return is_sorted

arr = [1,2,2,3]
print(is_sorted(arr))
