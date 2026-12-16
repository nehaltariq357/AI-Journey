


# 

import pandas as pd
data = {
    "Name" :["ali","Hamza","javed","waqas","ahmed","nehal","bilal","saqib"],
    "Age":[20,None,22,23,24,25,26,27],
    "Salary":[20000,None,40000,50000,60000,70000,80000,90000],
    "Performance_Score":[85,None,95,89,92,99,77,88]
}

df = pd.DataFrame(data)
print("sample dataframe")
print(df)

# linear,polynomial,time
df.interpolate(method="linear",axis=0,inplace=True)