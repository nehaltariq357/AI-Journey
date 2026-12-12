
import numpy as np 

arr1 = np.array([[1,2,3],[4,5,6]]) # 2,3
arr2 = np.array([1,2]) # 1d array # 2,

result = arr1+arr2
print(result) # error size different, use reshape to make array same in size