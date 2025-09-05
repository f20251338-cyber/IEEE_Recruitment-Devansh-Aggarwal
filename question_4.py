import numpy as np

# Create a 5x5 matrix with random integers between 1 and 100
matrix = np.random.randint(1, 101, size=(5, 5))
print("Matrix (5x5):")
print(matrix)

# Extract middle 3x3 matrix
middle = matrix[1:4, 1:4]   # rows 1–3, cols 1–3
print("\nMiddle 3x3 Matrix:")
print(middle)

# Extract first row and last column
first_row = middle[0, :]    # first row
last_col = middle[:, -1]    # last column
print("\nFirst row:", first_row)
print("Last column:", last_col)

# Dot product
dot_product = np.dot(first_row, last_col)
print("\nDot Product of first row and last column:", dot_product)
