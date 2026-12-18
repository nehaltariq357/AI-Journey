
import numpy as np

# Create a NumPy array with the int32 data type.
# Use nbytes to find the total storage used by the elements.
# Return the number of bytes as an integer.

def calculate_array_memory_usage(nums):
    arr = np.array(nums,dtype=np.int32)
    return int(arr.nbytes)
    



res = [1,2,3]
print(calculate_array_memory_usage(res))