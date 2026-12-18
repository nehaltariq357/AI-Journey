
import numpy as np

# Create a NumPy array from the input list.
# Use a slice with step k, starting at index zero.
# Return the selected elements as a Python list.

def extract_every_kth_element(nums, k):
    arr = np.array(nums)
    return arr[0::k].tolist()
    pass

print(extract_every_kth_element([1, 2, 3, 4, 5, 6, 7],2))