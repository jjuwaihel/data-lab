import urllib.parse
from sqlalchemy import create_engine

def get_engine():
    """Return a SQLAlchemy engine for the local DataLab database."""
    conn = ("DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=DataLab;"
        "Trusted_Connection=yes;TrustServerCertificate=yes;")
    engine = create_engine("mssql+pyodbc:///?odbc_connect=" + urllib.parse.quote_plus(conn),
                       fast_executemany=True)
    return engine

