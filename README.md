# Cambridge Police Department Data Pipeline

An end-to-end data engineering project that extracts public incident data from the [Cambridge Police Department Open Data Portal](https://data.cambridgema.gov/Public-Safety/Daily-Police-Log/3gki-wyrb/about_data), validates and transforms the records, loads them into PostgreSQL and presents the results through an interactive Metabase dashboard.

<br>

## Overview

This project uses an ETL workflow to collect and process daily incident records published by the Cambridge Police Department in Cambridge, Massachusetts.

The pipeline retrieves data through the Socrata Open Data API, performs data quality checks, cleans and transforms the records using Python and Pandas, and loads the processed data into a PostgreSQL database.

Metabase connects to the database to provide interactive visualizations of recent and historical incident trends. The entire environment runs locally using Docker Compose.

<br>

## Features

- **API Data Extraction:** Retrieves Cambridge Police Department incident records from the Socrata Open Data API using Python.
- **Data Validation:** Checks the incoming dataset structure, required fields, numeric incident IDs and datetime formats before loading.
- **Data Cleaning:** Removes duplicate records and invalid incident IDs.
- **Data Transformation:** Converts timestamps and extracts year, month, day, hour, minute and second into separate columns for easier analysis.
- **PostgreSQL Data Storage:** Stores processed incident records in a relational database with a defined schema and primary key constraint.
- **Workflow Orchestration:** Uses Prefect to organize pipeline tasks, track execution and handle retries.
- **Data Visualization:** Uses Metabase to create dashboards showing incident trends by date, incident type and time of day.
- **Containerized Environment:** Uses Docker Compose to run PostgreSQL, pgAdmin and Metabase locally.

<br>

## Architecture and Data Flow

The pipeline is organized into separate Python modules, with each module responsible for one stage of the ETL process.

1. **Extract:** The pipeline connects to the Socrata API and retrieves the available Cambridge Police incident records.
2. **Validate:** The incoming data is checked for the expected columns, missing required values, numeric IDs and valid datetime values.
3. **Transform:** Duplicate records and invalid IDs are removed. The incident timestamp is converted into separate date and time fields.
4. **Load:** The transformed records are loaded into the `cpd_incidents` table in PostgreSQL.
5. **Visualize:** Metabase connects to PostgreSQL and uses SQL queries to display recent and historical incident trends.

The project uses two separate PostgreSQL databases:

- **CPD Database (`cpd_db`):** Stores the processed police incident records.
- **Metabase Application Database (`metabaseappdb`):** Stores Metabase configuration and application data.

This separation keeps the actual incident records independent from Metabase's internal application data.

### Data Flow Diagram

![ETL Data Flow Diagram](demo/data-flow.png)

<br>

## Application Demo

The project runs locally and is not currently deployed to the internet. The following screenshots demonstrate the Metabase dashboard and the supporting database environment.

### Metabase Dashboard

The dashboard provides an overview of recent and historical Cambridge Police incident trends.

![Metabase Dashboard](demo/metabase-dashboard.png)

### PostgreSQL Database

The processed incident records are stored in the `cpd_incidents` table.

![PostgreSQL Incident Records](demo/postgres-incident-records.png)

### Docker Environment

Docker Compose manages the containers required to run the database, database administration tool and analytics platform.

![Docker Containers](demo/docker-containers.png)

<br>

## Technologies Used

- Python as primary programming language.
- Pandas for data validation, cleaning, transformation and manipulation.
- Prefect to organize, orchestrate and monitor ETL workflow execution.
- PostgreSQL for relational database storing transformed incident records.
- SQLAlchemy ORM for database operations.
- Metabase business intelligence platform to query and visualize incident data.
- pgAdmin web-based tool for managing and inspecting PostgreSQL databases.
- Docker and Docker Compose to run and manage the local application environment.

<br>

## Main Files and Modules

**`etl_pipeline.py`**

Defines the main Prefect flow and controls the execution order of the ETL process.

**`etl/extract.py`**

Connects to the Socrata Open Data API and retrieves Cambridge Police incident records.

**`etl/validate.py`**

Contains the data quality checks applied to the extracted dataset.

**`etl/transform.py`**

Handles data cleaning and transformation.

**`etl/load.py`**

Creates the PostgreSQL incident table and loads the transformed records into the database.

**`compose.yaml`**

Defines the Docker Compose environment, including the CPD PostgreSQL database, Metabase application database, pgAdmin and Metabase services.

<br>

## Database Design

The application uses PostgreSQL to store processed records in a table named `cpd_incidents`. Each record contains the following fields:

| Column | Description |
|---|---|
| `id` | Unique incident identifier and primary key |
| `date_time` | Original incident timestamp |
| `type` | Incident category |
| `subtype` | Incident subcategory |
| `location` | Incident location |
| `description` | Incident description |
| `last_updated` | Last update timestamp from the source |
| `year` | Year extracted from the incident timestamp |
| `month` | Month extracted from the incident timestamp |
| `day` | Day extracted from the incident timestamp |
| `hour` | Hour extracted from the incident timestamp |
| `minute` | Minute extracted from the incident timestamp |
| `second` | Second extracted from the incident timestamp |

<br>

## Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

- Python 3.12 or later
- Docker Desktop installed and running
- Git installed
- A code editor such as Visual Studio Code
- [A Socrata API token](https://dev.socrata.com/docs/app-tokens.html)

### 1. Clone the repository

```bash
git clone https://github.com/fathimadeenaz/crime-data-pipeline.git
```

### 2. Navigate into the project directory and create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root directory and add the following:

```env
SOCRATA_APP_TOKEN=<your-socrata-api-token>

POSTGRES_USER=<your-postgres-username>
POSTGRES_PASSWORD=<your-postgres-password>
POSTGRES_DB=<your-postgres-database-name>

PGADMIN_DEFAULT_EMAIL=<your-pgadmin-email>
PGADMIN_DEFAULT_PASSWORD=<your-pgadmin-password>

METABASE_DB_USER=<your-metabase-username>
METABASE_DB_PASSWORD=<your-metabase-password>
METABASE_DB_NAME=<your-metabase-database-name>
```

### 6. Start the Docker environment

With Docker Desktop running, execute:

```bash
docker compose up -d
```

This starts the following services:

| Service | Local URL / Port |
|---|---|
| CPD PostgreSQL | `localhost:5433` |
| pgAdmin | `http://localhost:8081` |
| Metabase | `http://localhost:3000` |
| Metabase PostgreSQL | `localhost:5434` |

Check the container status:

```bash
docker compose ps
```

### 7. Run the ETL pipeline

With the virtual environment activated and Docker services running, execute:

```bash
python -c "from etl_pipeline import etl; etl()"
```

### 8. Access pgAdmin

Open the following URL:

```text
http://localhost:8081
```

Sign in using the email and password configured in your `.env` file.

To connect pgAdmin to the CPD PostgreSQL database, create a new server connection with these settings:

- **Host:** `postgres_cpd`
- **Port:** `5432`
- **Maintenance Database:** `cpd_db`
- **Username:** Value of `POSTGRES_USER`
- **Password:** Value of `POSTGRES_PASSWORD`

### 9. Access Metabase

Open the following URL:

```text
http://localhost:3000
```

Complete the initial Metabase setup if this is your first time running it.

When adding the CPD database as a data source, use:

- **Database type:** PostgreSQL
- **Host:** `postgres_cpd`
- **Port:** `5432`
- **Database name:** `cpd_db`
- **Username:** Value of `POSTGRES_USER`
- **Password:** Value of `POSTGRES_PASSWORD`

Once connected, the `cpd_incidents` table can be queried to create visualizations and dashboards.

<br>

## Future Improvements

Potential enhancements for future versions include:

- Add incremental loading to process only new or updated incident records instead of refreshing the entire table.
- Introduce database indexes and optimize queries for larger datasets.
- Add more dashboard filters and analytical views.
- Expand the pipeline to support additional public safety datasets.