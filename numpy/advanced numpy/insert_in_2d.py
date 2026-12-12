
import numpy as np

arr_2d = np.array([[1,2],[3,4]])
new_2d = np.insert(arr_2d,1,[5,6],axis=1)
print(arr_2d)
# [[1 2] # 0
#  [3 4] # 1 ]

print(new_2d) 

# print(new_2d) 
# [[1 2] # 0
#  [5 6] # 1 
#  [3 4] #2]