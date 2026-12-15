

#removing column
# drop method
# delete any column and row
import pandas as pd
data = {
    "Name" :["ali","hamza","javed","waqas","ahmed","nehal","bilal","saqib"],
    "Age":[20,21,22,23,24,25,26,27],
    "Salary":[20000,30000,40000,50000,60000,70000,80000,90000],
    "Performance_Score":[85,90,95,89,92,99,77,88]
}

df = pd.DataFrame(data)
print("sample dataframe")
print(df)


# df.drop(columns=["ColumnName"],inplace=True)
# inplace=True means is it modify the original dataframe directly
# inplace=False means is returns the new dataframe 

# single column remove
# df.drop(columns=["Performance_Score"],inplace=True)
# print(df)

# multiple column remove
df.drop(columns=["Performance_Score","Age"],inplace=True)
print(df)