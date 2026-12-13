
import pandas as pd

# # df = pd.read_csv("sales_data_sample.csv",encoding="latin1")
# df = pd.read_excel("sample_super_store.xlsx", engine="xlrd")
# df = pd.read_json("sample_Data.json",encoding="utf-8")
# df = pd.read_csv("output.csv",encoding="utf-8")
df = pd.read_json("output.json")
print(df)

