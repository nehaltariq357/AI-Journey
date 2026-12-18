
import numpy as np

# Create a NumPy array from the given list.
# Use a negative slice step to reverse the elements.
# Return the reversed array as a Python list.

def reverse_numpy_array(nums):
    arr = np.array(nums)
    return arr[::-1].tolist()
    

print(reverse_numpy_array([1,2,3,4]))