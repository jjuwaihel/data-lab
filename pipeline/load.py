from sqlalchemy.types import NVARCHAR

# Fixed NVARCHAR sizes from the source data; MAX would waste memory and slow inserts.
STAGING_TYPE = {"Invoice": NVARCHAR(20), "StockCode": NVARCHAR(20),
                 "Description": NVARCHAR(200), "Country": NVARCHAR(50)}

def load_staging(df, engine, table="stg_online_retail"):
    """Replace the staging table with df and return its row count in SQL Server."""
    df.to_sql(table, engine, schema="dbo", if_exists="replace", index=False,
              chunksize=10000, dtype=STAGING_TYPE)
    with engine.connect() as conn:
        count = conn.exec_driver_sql(f"SELECT COUNT(*) FROM dbo.{table}").scalar()
    return count