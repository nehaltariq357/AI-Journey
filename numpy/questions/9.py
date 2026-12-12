import numpy as np

# Create a NumPy array from the given input.
# Find its shape using the shape property.
# Return the shape as a Python list.

def find_array_shape(matrix):
    arr= np.array(matrix)
    shape= arr.shape
    return list(shape) # [3, 2]

res = find_array_shape([[1,2],[2,4],[5,6]])
print(res) #(3, 2)