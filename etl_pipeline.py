
from etl.extract import extract_data
from etl.validate import validate_data
from etl.transform import transform_data
from etl.load import load_into_postgres
from prefect import flow

@flow(name="cpd_incident_etl", log_prints=True)
def etl():
    print("Extracting data...")
    extracted_df = extract_data()
    print("Extracted data successfully!")

    print("Performing data quality checks...")
    validated_df = validate_data(extracted_df)
    print("Data quality checks completed!")

    print("Performing data transformations...")
    transformed_df = transform_data(validated_df)
    print("Data transformations completed!")

    print("Importing data into PostgreSQL...")
    load_into_postgres(transformed_df)
    print("Data importing complete!")

if __name__ == "__main__":
    etl.serve(
        name="cpd-pipeline-deployment",
        cron="0 0 * * *"
    )