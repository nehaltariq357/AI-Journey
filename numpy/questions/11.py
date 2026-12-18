
import numpy as np

# Create a NumPy array with the int16 data type.
# Use itemsize to find the number of bytes per element.
# Return the element size as an integer.

def find_array_element_size(nums):
    arr = np.array(nums,dtype=np.int16)
    return int(arr.itemsize)

res = [1,2,3]

print(find_array_element_size(res))