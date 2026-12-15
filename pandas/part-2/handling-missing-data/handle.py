# # handle means:
# two options:
# 1- remove the value 
# or 
# 2- fill the value 


# how to drop missing data
#dropna() 
# remove any column or rows values

# df.dropna(axis=0,inplace=True)

# axis = 0 means drop rows with missing values
# axis = 1 means drop columns with missing values
# inplace=True means is it modify the original dataframe directly
# inplace=False means is returns the new dataframe 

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


# Nan values remove
df.dropna(inplace=True)
print(df)


