import numpy as np

# Use NumPy with a negative step to generate decreasing numbers.
# Return the values before reaching or passing stop as a list.

def create_descending_array(start, stop, step):
    return np.arange(start,stop,step).tolist()
    # Write your code here
    pass

result = create_descending_array(10,0,-2)
print(result)