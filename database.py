import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_FOLDER = os.path.join(BASE_DIR, "database")
DATA_FOLDER = os.path.join(BASE_DIR, "data")

DB_PATH = os.path.join(DB_FOLDER, "sales.db")
CSV_PATH = os.path.join(DATA_FOLDER, "sales_data.csv")


def create_database():

    os.makedirs(DB_FOLDER, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_csv(CSV_PATH)

    df.to_sql(
        "sales",
        conn,
        if_exists="replace",
        index=False
    )

    conn.commit()
    conn.close()

    print("Database created.")


def execute_query(sql):

    # Automatically create database if missing
    if not os.path.exists(DB_PATH):
        create_database()

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(sql, conn)

    conn.close()

    return df


if __name__ == "__main__":
    create_database()