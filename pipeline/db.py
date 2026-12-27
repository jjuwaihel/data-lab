import os
import urllib.parse
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()          # reads .env into the environment, once, when the module is imported


def get_engine():
    """Return a SQLAlchemy engine built from DB_* settings in .env."""
    driver = os.getenv("DB_DRIVER")
    server = os.getenv("DB_SERVER")
    database = os.getenv("DB_NAME")
    if not all([driver, server, database]):
        raise ValueError("Missing DB settings: copy .env.example to .env and fill it in")
    conn = (f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};"
            "Trusted_Connection=yes;TrustServerCertificate=yes;")
    engine = create_engine("mssql+pyodbc:///?odbc_connect=" + urllib.parse.quote_plus(conn),
                           fast_executemany=True)
    return engine



