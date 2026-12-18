
import numpy as np

# Create a NumPy array from the list.
# Use start and stop indices to select a slice.
# Return the slice as a Python list.

def extract_array_slice(nums, start, stop):
    arr = np.array(nums)
    slicing = arr[start:stop]
    return slicing.tolist()

print(extract_array_slice([2,4,6,8,10],1,4))