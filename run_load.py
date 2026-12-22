from pipeline.db import get_engine
from pipeline.extract import read_retail_csv
from pipeline.load import load_staging


def main():
    """Load the Online Retail CSV into SQL Server staging and check row counts."""
    df = read_retail_csv()                      # read the CSV (default path)
    n = load_staging(df, get_engine())              # load it; the second argument is an engine
    print(len(df), "rows in CSV;", n, "rows in SQL Server")
    assert n == len(df), "Row counts don't match"


if __name__ == "__main__":
    main()