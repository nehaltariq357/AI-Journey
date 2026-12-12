

import numpy as np

arr = np.array([1,2,np.nan,4,np.nan,6])

cleaned_arr = np.nan_to_num(arr) # [1. 2. 0. 4. 0. 6.]
cleaned_arr = np.nan_to_num(arr,nan=100) # [  1.   2. 100.   4. 100.   6.]
print(cleaned_arr)