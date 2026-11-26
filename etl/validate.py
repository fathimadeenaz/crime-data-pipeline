
from datetime import datetime
from collections import Counter
import pandas as pd
from prefect import task

def check_valid_schema(df):
    SCHEMA_COLS = [
        'date_time',
        'id',
        'type',
        'subtype',
        'location',
        'last_updated',
        'description'
    ]

    if Counter(df.columns) != Counter(SCHEMA_COLS):
        raise ValueError(
            "Schema does not match with the expected schema."
        )


def check_numeric_id(df):
    df['id'] = pd.to_numeric(
        df['id'],
        errors='coerce'
    )
    return df


def verify_datetime(df):
    df.apply(
        lambda row: datetime.fromisoformat(
            str(row['date_time'])
        ),
        axis=1
    )


def check_missing_values(df):
    REQUIRED_COLS = [
        'date_time',
        'id',
        'type',
        'location'
    ]

    for col in REQUIRED_COLS:
        if df[col].isnull().sum() > 0:
            raise ValueError(
                f"Missing values are present in the '{col}' attribute."
            )

@task
def validate_data(df):
    print("Checking dataset schema.")
    check_valid_schema(df)

    print("Checking missing values.")
    check_missing_values(df)

    print("Checking numeric IDs.")
    df = check_numeric_id(df)

    print("Checking datetime format.")
    verify_datetime(df)

    print("Data validation completed.")

    return df