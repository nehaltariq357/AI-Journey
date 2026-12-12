import numpy as np

# Use NumPy to generate consecutive integers from start to stop.
# Do not include stop in the returned list.

def create_range_array(start, stop):
    return np.arange(start,stop).tolist()
    # Write your code here
    pass

result = create_range_array(0,10)
print(result)