
"""
concatination:
combine dataframe into vertically(row-wise) or horizontally(column-wise)

pd.concate([df1,df2],axis= 0, ignore_index = True)
[df1,df2] = dataframes
axis= 0 --> row wise combine , 1 means column wise combine
ignore_index = True --> reset index , combine dataframe
"""
import pandas as pd

#vertically

# region1

df_region1 = pd.DataFrame({
    "CustomerID" :[1,2],
    "Name" :["Ali","Hamza"],
})

#region2
df_region2 = pd.DataFrame({
    "CustomerID" :[3,4],
    "Name" :["Ahmed","Saqib"],
})


# concatinate vertically
df_concate = pd.concat([df_region1,df_region2],axis=0,ignore_index=True)

print(df_concate)

# horizontally
df_concate_h = pd.concat([df_region1,df_region2],axis=1,ignore_index=True)
print(df_concate_h)