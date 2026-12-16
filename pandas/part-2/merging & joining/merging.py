
"""
merging:
combining rows of 2 or more dataframes based on a common key column.

pd.merge(df1,df2,on="Column_Name",how="type of join")
on="Column_Name" --> in both dataFrames , whose column is same , whose rows we need to merge
how="type of join" --> which merging type we need to join (inner,outer,left,right,cross)
"""

import pandas as pd

# customer dataFrame
df_customers= pd.DataFrame({
    "CustomerID":[1,2,3],
    "Name":["Ali","Hamza","Ahmed"]
})

# order dataFrame
df_orders = pd.DataFrame({
    "CustomerID":[1,2,4],
    "OrderAmount":[250,450,350]
})

#merge
#common column is custerId

df_merged = pd.merge(df_customers,df_orders,on="CustomerID",how="inner")
print("inner join")
print(df_merged)