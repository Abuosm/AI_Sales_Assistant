import sqlite3
import pandas as pd
import os

DB_PATH = "database/sales.db"
CSV_PATH = "data/sales_data.csv"


def create_database():

    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_csv(CSV_PATH)

    df.to_sql(
        "sales",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print("Database Created Successfully!")

def execute_query(sql):
    """
    Execute a SQL query and return the results as a pandas DataFrame.
    """
    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(sql, conn)

    conn.close()

    return df
if __name__ == "__main__":
    create_database()