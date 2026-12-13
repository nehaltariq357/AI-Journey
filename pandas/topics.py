# # 1- how big is your dataset
# # 2- what are the names of the colums
# pandas give 2 attributes to solve this problem:
# shape(return tuple(rows,colums)) and colums(return (columsn names))

import pandas as pd

data = {
    "Name" :["ali","hamza","javed","waqas","ahmed","nehal","bilal","saqib"],
    "Age":[20,21,22,23,24,25,26,27],
    "Salary":[20000,30000,40000,50000,60000,70000,80000,90000],
    "Performance Score":[85,90,95,89,92,99,77,88]
}

df = pd.DataFrame(data)
print(df)
print(f"shape: {df.shape}")
print(f"colum name: {df.columns}")