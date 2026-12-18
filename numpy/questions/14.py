
import numpy as np

# Convert the list into a NumPy array.
# Access the given index and return its value as an integer.

def access_array_element(nums, index):
    arr = np.array(nums)
    return int(arr[index])
    

print(access_array_element([2,4,6],1))
