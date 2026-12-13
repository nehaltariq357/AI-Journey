data = {
    "Name" :["ali","hamza","javed","waqas","ahmed","nehal","bilal","saqib"],
    "Age":[20,21,22,23,24,25,26,27],
    "Salary":[20000,30000,40000,50000,60000,70000,80000,90000],
    "Performance Score":[85,90,95,89,92,99,77,88]
}
import pandas as pd
df = pd.DataFrame(data)
print("sample dataframe")
print(df)

# signle condition:
high_salary = df[df["Salary"]>50000] 
print("employee with salary > 50000")
print(high_salary)

# multiple condition , salry > 50 and age > 30

mul_condition = df[(df["Age"]>20) & (df["Salary"]>50000)]
print("employee list age > 30+ , salary 50+")
print(mul_condition)