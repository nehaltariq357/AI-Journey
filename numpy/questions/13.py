
import numpy as np

# Create a NumPy array from the given numbers.
# Use astype to convert the array to int32 without rounding.
# Return the converted array as a Python list.

def convert_decimal_array_to_integer(nums):
    arr = np.array(nums)
    new_arr = arr.astype(np.int32)
    return new_arr.tolist()

    

res = [1.5, 2.8, 3.9] # [1, 2, 3] Decimal part remove ho gaya, rounding nahi hui.
print(convert_decimal_array_to_integer(res))