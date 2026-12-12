import numpy as np

# Use NumPy to create a square identity matrix with integer values.
# Return the matrix as a nested Python list.

def create_identity_matrix(n):
    return np.eye(n,dtype=int).tolist()
    

result = create_identity_matrix(5)
print(result)