import pyodbc

conn_str = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=master;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

with pyodbc.connect(conn_str, timeout=5) as conn:
    row = conn.cursor().execute("SELECT @@VERSION").fetchone()
    print(row[0])