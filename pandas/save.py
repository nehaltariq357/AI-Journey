
import pandas as pd

data = {
    "Name":["ali","hamza","ahmed"],
    "age":[10,20,30],
    "City":["karachi","lahore","islamabad"]
}

df = pd.DataFrame(data)

print(df)

# save in cvs file

# df.to_csv("output.csv",index=False)

#save in excel file
# df.to_excel("output.xlsx",index=False)

#save in json file

df.to_json("output.json",index=False)