# Patient Data Pipeline

Loads raw patient CSV data into PostgreSQL and transforms it into a FHIR-compatible format.

## Prerequisites

- Python 3.10+
- PostgreSQL running on `localhost:5432`

## Setup

1. **Create and activate a virtual environment:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Create the database tables:**

   Run the SQL scripts against your PostgreSQL database:

   ```bash
   sudo -u db_user psql -d db_name -f sql/create_raw_table.sql
   sudo -u db_user psql -d db_name -f sql/create_fhir_table.sql
   ```

4. **Create a `.env` file** with your database credentials:

   ```
   DB_HOST=db_host
   DB_NAME=db_name
   DB_USER=db_user
   DB_PASSWORD=db_password
   DB_PORT=db_port
   ```

5. **Add your data:**

   Place your patient CSV file at `data/raw/patient.csv`.

## Running the Pipeline

**Step 1 — Load raw data into PostgreSQL:**

```bash
python -m scripts.load_raw
```

Reads `data/raw/patient.csv` and inserts rows into the `raw_patient` table.

**Step 2 — Transform into FHIR format:**

```bash
python -m scripts.transform
```

Reads from `raw_patient`, transforms the data, and inserts into `fhir_patient`.

### Run Everything at Once

Alternatively, you can run the entire pipeline with a single command:

```bash
./run_pipeline.sh
```

This will set up the virtual environment, install dependencies, create the database tables, load the raw data, and run the transformation.

## Project Structure

```
config/db_config.py       # PostgreSQL connection config
scripts/load_raw.py       # CSV → raw_patient loader
scripts/transform.py      # raw_patient → fhir_patient transform
sql/create_raw_table.sql  # raw_patient table definition
sql/create_fhir_table.sql # fhir_patient table definition
data/raw/                 # Raw CSV input files
```
