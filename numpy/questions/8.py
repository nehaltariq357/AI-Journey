import numpy as np

# Convert the given input into a NumPy array.
# Use the array property that gives the number of dimensions.
# Return the result as an integer.

def find_array_dimensions(matrix):
    arr = np.array(matrix)
    dim = arr.ndim
    return dim # 1 --> 1d

result = find_array_dimensions([1, 2, 3, 4, 5])
print(result)