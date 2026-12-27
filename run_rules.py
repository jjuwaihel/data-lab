import pandas as pd 
from pipeline.db import get_engine
from pipeline.extract import read_retail_csv
from pipeline.rules import check_nulls, check_positive, check_duplicates, check_stockcode_format, check_cancel_consistency, check_invalid_country, check_date_range

def main():
    df = read_retail_csv()
    total = len(df)

    results = [("check_nulls", "Customer ID", len(check_nulls(df,"Customer ID")))
               , ("check_positive", "Price", len(check_positive(df, "Price")))
               , ("check_duplicates", None, len(check_duplicates(df)))
               , ("check_stockcode_format", "StockCode", len(check_stockcode_format(df)))
               , ("check_cancel_consistency", "Invoice and Quantity", len(check_cancel_consistency(df)))
               , ("check_invalid_country", "Country", len(check_invalid_country(df, ["Unspecified", "European Community", "RSA"])))
               , ("check_date_range", "InvoiceDate", len(check_date_range(df,"InvoiceDate",pd.Timestamp("2009-12-01"),pd.Timestamp("2011-12-10"))))
               , ("check_nulls", "Description", len(check_nulls(df,"Description")))
               ]

    report = pd.DataFrame(results, columns=["rule_name","column_name", "failed_rows"])
    report["total_rows"] = total

    report.to_sql("dq_failures", get_engine(), schema="dbo", if_exists="append", index=False)

    print(f"Wrote {len(report)} rows to dq_failures")

if __name__ == "__main__":
    main()