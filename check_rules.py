from pipeline.extract import read_retail_csv
from pipeline.rules import check_nulls, check_positive, check_duplicates

df = read_retail_csv()
print("Null Customer ID:", len(check_nulls(df,"Customer ID" )))
print("Price <= 0:      ", len(check_positive(df, "Price")))
print("Duplicates:      ", len(check_duplicates(df)))

