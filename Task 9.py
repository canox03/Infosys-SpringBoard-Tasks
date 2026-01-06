def is_toeplitz(matrix):
    """
    A Toeplitz matrix has the same elements along each diagonal.
    """
    rows, cols = len(matrix), len(matrix[0])
    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][j] != matrix[i - 1][j - 1]:
                return False
    return True


def is_symmetric(matrix):
    """
    A matrix is symmetric if it equals its transpose.
    (Must be square)
    """
    n = len(matrix)
    for i in range(n):
        for j in range(i, n):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True


def row_with_max_sum(matrix):
    """
    Returns index and value of the row with the maximum sum.
    """
    max_sum = float("-inf")
    max_row = -1

    for i, row in enumerate(matrix):
        row_sum = sum(row)
        if row_sum > max_sum:
            max_sum = row_sum
            max_row = i

    return max_row, max_sum


def rotate_90_clockwise(matrix):
    """
    Rotates the matrix 90 degrees clockwise.
    """
    # Transpose + reverse each row
    return [list(row) for row in zip(*matrix[::-1])]


# ------------------- Example Usage -------------------

matrix = [
    [1, 2, 3],
    [4, 1, 2],
    [5, 4, 1]
]

print("Matrix:")
for row in matrix:
    print(row)

print("\nIs Toeplitz:", is_toeplitz(matrix))
print("Is Symmetric:", is_symmetric(matrix))

row_index, max_sum = row_with_max_sum(matrix)
print(f"Row with max sum: Row {row_index}, Sum = {max_sum}")

rotated = rotate_90_clockwise(matrix)
print("\nMatrix rotated 90° clockwise:")
for row in rotated:
    print(row)
