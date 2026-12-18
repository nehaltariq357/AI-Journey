
import pandas as pd
import numpy as np

#loadding dataset

df = pd.read_csv(r"employee dataset\indian_employee_data-indian_employee_data.csv")
print(df.head())

# checking the missing values
print("missing values in each column")
print(df.isnull().sum())

#filling missing values
df["Salary (INR)"] = df["Salary (INR)"].fillna(
    df["Salary (INR)"].mean()
)

df["Performance Rating"] = df["Performance Rating"].fillna(
    df["Performance Rating"].median()
)
# infinite value identity and replace

# changing infinite value to nan
df.replace([np.inf,-np.inf],np.nan,inplace=True)

# changing nan value to average value
df.fillna(df.mean(numeric_only=True),inplace=True)

# remove duplicate records

df.drop_duplicates(inplace=True)

# replace negative salary
df["Salary (INR)"] = np.where(
    df["Salary (INR)"] < 0,
    df["Salary (INR)"].mean(),
    df["Salary (INR)"]
)

# higer salary

salary_mean = df["Salary (INR)"].mean()
salary_std = df["Salary (INR)"].std()
lower_bound = salary_mean - (3* salary_std)
upper_bound = salary_mean + (3* salary_std)

# remove rows where salary is too high or too low

df = df[
    (df["Salary (INR)"] >= lower_bound) &
    (df["Salary (INR)"] <= upper_bound)
]

df.to_csv("cleaned_employee_data.csv",index=False)

print("data cleaning completed! saved as 'cleaned_employee_data.csv'")