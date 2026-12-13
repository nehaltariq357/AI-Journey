
# head() aspect parameter(n) - default return top 5 when n is not

# tail() aspect parameter(n) - default return bottom 5 when n is not


import pandas as pd

df = pd.read_json("sample_Data.json")

print("display 10 rows of first")
fst=df.head(10)
print(fst)

print("display 10 rows of last")
lst = df.tail(10)
print(lst)