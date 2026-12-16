
# sorting data

# sorting data in 1 column
# sort_values() 

# df.sort_values(by="columnName",True/False,inplace=True)

# ascendingOrder = True
# descendingOrder = False

import pandas as pd

names = {
    "Name":["Ali","Hamza","Ahmed"],
    "Age":[28,32,22],
    "Salary":[10000,20000,30000],
}

df = pd.DataFrame(names)
print(names)

# descending order


df.sort_values(by="Age",ascending=False,inplace=True)
print(df)