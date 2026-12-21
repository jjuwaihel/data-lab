# Why set NVARCHAR(20) etc. instead of letting pandas choose? 
# My answer: nvarchar(max) will push spaces when exporting, it will allocate more space than needed. 

import urllib.parse
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.types import NVARCHAR

conn = ("DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=DataLab;"
        "Trusted_Connection=yes;TrustServerCertificate=yes;")
engine = create_engine("mssql+pyodbc:///?odbc_connect=" + urllib.parse.quote_plus(conn),
                       fast_executemany=True)

df = pd.read_csv("data/online_retail_II.csv", parse_dates=["InvoiceDate"])

df.to_sql("stg_online_retail", engine, schema="dbo", if_exists="replace", index=False,
          chunksize=10000,
          dtype={"Invoice": NVARCHAR(20), "StockCode": NVARCHAR(20),
                 "Description": NVARCHAR(200), "Country": NVARCHAR(50)})

with engine.connect() as c:
    n = c.exec_driver_sql("SELECT COUNT(*) FROM dbo.stg_online_retail").scalar()
print(len(df), "rows in CSV;", n, "rows in SQL Server")
assert n == len(df), "Row counts don't match"