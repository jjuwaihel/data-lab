from sqlalchemy import text
from pipeline.db import get_engine



def main():
    """Print the SQL Server version to prove the connection works."""
    with get_engine().connect() as conn:
        version = conn.execute(text("SELECT @@VERSION")).scalar()
    print(version)


if __name__ == "__main__":
    main()