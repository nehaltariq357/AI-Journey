import numpy as np

# Use NumPy to create an array of n ones.
# Return the array as a list of integers.

def create_ones(n):
    arr = np.ones(n,dtype=int)
    return arr
    

n = 5

result = create_ones(n)
print(result)