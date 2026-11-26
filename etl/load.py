
import os
import pandas as pd
import psycopg2
from dotenv import load_dotenv
from prefect import task
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

load_dotenv()

def create_postgres_table():
    print("Connecting to PostgreSQL...")
    conn = psycopg2.connect(
        host="localhost",
        port="5433",
        database=os.getenv("POSTGRES_DB", "cpd_db"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )
    try:
        create_table_query = """
            CREATE TABLE IF NOT EXISTS cpd_incidents (

                date_time TIMESTAMP,
                id BIGINT PRIMARY KEY,
                type TEXT,
                subtype TEXT,
                location TEXT,
                description TEXT,
                last_updated TIMESTAMP,

                year INTEGER,
                month INTEGER,
                day INTEGER,
                hour INTEGER,
                minute INTEGER,
                second INTEGER

            )
        """

        with conn.cursor() as cur:
            cur.execute(create_table_query)
        conn.commit()
        print("Table created or already exists.")
    finally:
        conn.close()


@task(retries=3, retry_delay_seconds=10)
def load_into_postgres(df):
    print("Starting PostgreSQL data loading...")
    create_postgres_table()
    df = df.copy()
    df["id"] = df["id"].astype("int64")
    df["last_updated"] = pd.to_datetime(
        df["last_updated"],
        errors="coerce"
    )

    connection_url = URL.create(
        "postgresql+psycopg2",
        username=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host="localhost",
        port=5433,
        database=os.getenv("POSTGRES_DB", "cpd_db")
    )
    engine = create_engine(connection_url)

    try:
        with engine.begin() as connection:
            connection.execute(
                text("TRUNCATE TABLE cpd_incidents")
            )
            df.to_sql(
                "cpd_incidents",
                con=connection,
                if_exists="append",
                index=False,
                chunksize=1000
            )
        print(f"Successfully loaded {len(df)} records.")

    finally:
        engine.dispose()