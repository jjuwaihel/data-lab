#Q1 no not all negative values coe from C invoices .. my guess is that its short of this aomount or a negative value is wrong
#Q2 i would prefer it to cast the type to a varchar instead of an integer
# as it is wont be in a sum or any arthamitic equation 
# but since the sall i wont hold a baln and its already saved as a number going for Int64 is the safer choice 
import pandas as pd
df = pd.read_csv("data/online_retail_II.csv", parse_dates=["InvoiceDate"])

# Ex 1: profile
print(df.dtypes)
print(df.isna().sum())

# Ex 2: find the problems
cancel = df["Invoice"].astype(str).str.startswith("C")
print("cancellations:", cancel.sum())
print("negative qty:", (df["Quantity"] < 0).sum())
print("price <= 0:", (df["Price"] <= 0).sum())
print("exact duplicates:", df.duplicated().sum())

# Ex 3: clean
before = len(df)
clean = df[df["Customer ID"].notna() & ~cancel & (df["Quantity"] > 0) & (df["Price"] > 0)].drop_duplicates()
clean["Customer ID"] = clean["Customer ID"].astype("Int64")
print(before, "->", len(clean), "rows")