
import pandas as pd

names = {
    "Name":["Ali","Hamza","Ahmed","saqib","javed"],
    "Age":[28,34,22,34,28],
    "Salary":[50000,60000,450000,52000,48000],
}

df = pd.DataFrame(names)
print(names)

grouped = df.groupby("Age")["Salary"].sum()
print(grouped)

"""
df.groupby("Age") --> it create groups based on the unique value in the age column
age = 22 --> [45000]
age = 28 --> [50000,48000]
age = 34 --> [60000,52000]
data ko group krna

now apply aggregation:

["Salary"].sum()
age = 22 --> [45000] = total salary = 45000
age = 28 --> [50000,48000] = total salary = 98000
age = 34 --> [60000,52000] = total salary = 112000
""" 
