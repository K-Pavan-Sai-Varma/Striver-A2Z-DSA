# Approach: Column-wise Bottom-to-Top Traversal
# Time Complexity: O(N²)
# Space Complexity: O(N²)

def rotate(matrix):
    res = []
    i = 0

    while i < len(matrix):
        temp = []

        for j in range(len(matrix) - 1, -1, -1):
            temp.append(matrix[j][i])

        res.append(temp)
        i += 1

    matrix[:] = res


matrix = [[1, 2, 1],
          [3, 4, 3],
          [5, 6, 5]]

rotate(matrix)
print(matrix)