import pandas as pd

# Read both sheets; sheet_name=None returns a dict {sheet name: DataFrame}

sheets = pd.read_excel("data/online_retail_II.xlsx", sheet_name=None)

for name , df in sheets.items():
    print(name, df.shape)

combined = pd.concat(sheets.values(),ignore_index=True)
print("Combined: ", combined.shape)
print(combined.dtypes)
print(combined.head())

combined.to_csv("data/online_retail_II.csv", index=False)
print("Saved data/online_retail_II.csv")


