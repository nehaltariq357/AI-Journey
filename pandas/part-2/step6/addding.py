# adding column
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

# adding column in dataframe have 2 methods
# 1- directly value assign
# 2-insert method --> add column in specific position

# 1 directly value assign
# square brackets df["new_column_name"] = someData

df["Bonus"] = df["Salary"] * 0.1
# print(df)


# 2 insert method
# df.insert(location,"colum_name","someData")

df.insert(0,"Emplyee ID",[10,20,30,40,50,60,70,80])
print(df)