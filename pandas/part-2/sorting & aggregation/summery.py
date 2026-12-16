
# summery statistic
# it provides numerical summery of columns(avg value, total value, min value, max value etc)
# df["columnName"].mean()
# df["columnName"].sum()
# df["columnName"].min()
# df["columnName"].max()


import pandas as pd

names = {
    "Name":["Ali","Hamza","Ahmed"],
    "Age":[28,32,22],
    "Salary":[10000,20000,30000],
}

df = pd.DataFrame(names)
print(names)

# avg salary
print("avg salary")
avg_salary = df["Salary"].mean()
print(avg_salary)