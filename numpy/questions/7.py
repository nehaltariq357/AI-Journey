import numpy as np

# Use NumPy to create a rectangular matrix with ones on diagonal k.
# Return the matrix as a nested list of integers.

def create_offset_diagonal_matrix(rows, cols, k):
    return np.eye(rows,cols,k,dtype=int).tolist()
    

result = create_offset_diagonal_matrix(3,3,1)
print(result)