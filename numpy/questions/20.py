
import numpy as np

# Create a two-dimensional NumPy array.
# Access the element using its row and column indices.
# Return the selected element as an integer.

def access_matrix_element(matrix, row, col):
    arr = np.array(matrix)
    return int(arr[row,col])
    pass


print(access_matrix_element([[1, 2, 3], [4, 5, 6], [7, 8, 9]],1,2))