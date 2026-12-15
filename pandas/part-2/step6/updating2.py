

#updating multiple column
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

# df.loc[row_index,"column_name"] = new_value
# it is a method, it used to access specific cell and update it
print("update value")
df.loc[6,"Salary"] = 55000
print(df)

# increasing salary by 5%
df["Salary"] = df["Salary"] * 1.05

print(df)