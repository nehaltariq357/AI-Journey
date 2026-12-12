import numpy as np

# Convert the matrix into a two-dimensional NumPy array.
# Use the size property to count all its elements.
# Return the total count as an integer.

def count_total_matrix_elements(matrix):
    arr = np.array(matrix)
    d1 = arr.reshape(2,3)
    count = d1.size
    return d1,int(count)

res = count_total_matrix_elements([1,2,3,4,5,6])
print(res)