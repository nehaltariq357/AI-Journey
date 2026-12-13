
#describe() --> method
#provide a summery of descriptive statistics for numerical columns in your dataframe

#step1- sample dataframe

import pandas as pd

data = {
    "Name" :["ali","hamza","javed","waqas","ahmed","nehal","bilal","saqib"],
    "Age":[20,21,22,23,24,25,26,27],
    "Salary":[20000,30000,40000,50000,60000,70000,80000,90000],
    "Performance Score":[85,90,95,89,92,99,77,88]
}

df = pd.DataFrame(data)
print("sample dataframe")
print(df)

print("descriptive statistics")
print(df.describe())