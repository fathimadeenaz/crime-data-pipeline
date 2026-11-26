import pandas as pd
from prefect import task

def remove_duplicates(df):
    return df.drop_duplicates(
        subset=["id"],
        keep="first"
    )

def remove_invalid_rows(df):
    return df.dropna(subset=['id'])

def split_datetime(df):
    df['date_time'] = pd.to_datetime(df['date_time'])
    df['year'] = df['date_time'].dt.year
    df['month'] = df['date_time'].dt.month
    df['day'] = df['date_time'].dt.day
    df['hour'] = df['date_time'].dt.hour
    df['minute'] = df['date_time'].dt.minute
    df['second'] = df['date_time'].dt.second
    return df

@task
def transform_data(df):
    print("Removing duplicate records.")
    df = remove_duplicates(df)

    print("Removing invalid records.")
    df = remove_invalid_rows(df)

    print("Splitting datetime columns.")
    df = split_datetime(df)

    print("Data transformation completed.")

    return df