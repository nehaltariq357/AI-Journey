
import numpy as np

# Convert the input list to a NumPy array.
# Assign value to the selected slice.
# Return the entire updated array as a Python list.

def replace_array_slice(nums, start, stop, value):
    arr = np.array(nums)
    arr[start:stop] = value
    return arr.tolist()
    
    pass

print(replace_array_slice([1,2,3,4,5],1,4,0))