import numpy as np

# Create a 5x5 matrix with random integers between 1 and 100
matrix = np.random.randint(1, 101, size=(5, 5))

# Print matrix in grid format
print("Matrix (5x5):")
print(matrix)

# Maximum, Minimum, Mean
print("\nMaximum:", matrix.max())
print("Minimum:", matrix.min())
print("Mean:", matrix.mean())

# Normalise values between 0 and 1
normalized = (matrix - matrix.min()) / (matrix.max() - matrix.min())
print("\nNormalized Matrix (0-1):")
print(normalized)

# Flatten matrix to 1D array and sort
flattened_sorted = np.sort(matrix.flatten())
print("\nFlattened & Sorted 1D Array:")
print(flattened_sorted)
