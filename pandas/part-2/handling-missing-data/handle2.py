

# fill the Nan values if risk of data loss
# fill with default values or calculated values

#fillna(defaultValue,inplace-true)
# this value(mean,median,0 etc) will replace with missing data

import pandas as pd
data = {
    "Name" :["ali",None,"javed","waqas","ahmed","nehal","bilal","saqib"],
    "Age":[20,None,22,23,24,25,26,27],
    "Salary":[20000,None,40000,50000,60000,70000,80000,90000],
    "Performance_Score":[85,None,95,89,92,99,77,88]
}

df = pd.DataFrame(data)
print("sample dataframe")
print(df) 

# default value filling
# df.fillna(0,inplace=True)
# print(df)

#calculated value missing

df["Age"].fillna(df["Age"].mean(),inplace=True)
df["Salary"].fillna(df["Salary"].mean(),inplace=True)
df["Performance_Score"].fillna(df["Performance_Score"].mean(),inplace=True)
print(df)