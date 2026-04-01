#!/usr/bin/env bash
set -e

echo "=== Setting up virtual environment ==="
python3 -m venv .venv
source .venv/bin/activate

echo "=== Installing dependencies ==="
pip install -r requirements.txt

echo "=== Creating database tables ==="
set -a
source .env
set +a
export PGPASSWORD=$DB_PASSWORD
psql -h "$DB_HOST" -U "$DB_USER" -d "$DB_NAME" -p "$DB_PORT" -f sql/create_raw_table.sql
psql -h "$DB_HOST" -U "$DB_USER" -d "$DB_NAME" -p "$DB_PORT" -f sql/create_fhir_table.sql
unset PGPASSWORD

echo "=== Loading raw data ==="
python -m scripts.load_raw

echo "=== Transforming to FHIR format ==="
python -m scripts.transform

echo "=== Pipeline complete ==="
