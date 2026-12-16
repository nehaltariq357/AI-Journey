
import pandas as pd
# how to group multiples columns
# group name and age 
# calculate its salary
names = {
    "Name":["Ali","Hamza","Ahmed","saqib","javed"],
    "Age":[28,34,22,34,28],
    "Salary":[50000,60000,450000,52000,48000],
}

df = pd.DataFrame(names)
print(names)

grouped = df.groupby(["Name","Age"])["Salary"].sum()
print(grouped)

