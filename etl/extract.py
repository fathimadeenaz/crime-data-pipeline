import pandas as pd
from sodapy import Socrata
from dotenv import load_dotenv
import os
from prefect import task

load_dotenv()

@task(retries=3, retry_delay_seconds=[10, 10, 10])
def extract_data():
    APP_TOKEN = os.getenv("SOCRATA_APP_TOKEN")
    DATASET_ID = "3gki-wyrb"

    client = Socrata(
        "data.cambridgema.gov",
        APP_TOKEN,
        timeout=30
    )
    results = client.get_all(DATASET_ID)

    results_df = pd.DataFrame.from_records(results)
    return results_df