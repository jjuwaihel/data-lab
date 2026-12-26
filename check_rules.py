from pipeline.extract import read_retail_csv
from pipeline.rules import check_nulls, check_positive, check_duplicates
from pipeline.rules import check_stockcode_format, check_cancel_consistency, check_invalid_country, check_date_range

df = read_retail_csv()
print("Null Customer ID:", len(check_nulls(df,"Customer ID" )))
print("Price <= 0:      ", len(check_positive(df, "Price")))
print("Duplicates:      ", len(check_duplicates(df)))

print("Stock Code Format:", len(check_stockcode_format(df)))
print("Cancel Consistency:", len(check_cancel_consistency(df)))
print("Invalid Country Name:", len(check_invalid_country(df,["RSA","European Community"])))
print("Invalid Invoice Date:",len(check_date_range(df,'2009-01-01',"20111212")))
                                 