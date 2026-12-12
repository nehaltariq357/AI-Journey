
import numpy as np

arr = np.array([1,2,3,4,5,6])
arr_2d = np.array([[10,20,30],[40,50,60]])
# slite() equal divide
print(np.split(arr,2)) # [array([1, 2, 3]), array([4, 5, 6])]

#hsplit
print(np.hsplit(arr,2)) # [array([1, 2, 3]), array([4, 5, 6])]

#vsplit

print(np.vsplit(arr_2d,2)) # [array([[10, 20, 30]]), array([[40, 50, 60]])]