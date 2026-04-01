import pandas as pd
from config.db_config import get_connection


df = pd.read_csv("data/raw/patient.csv")

df = df.where(pd.notnull(df), None)
records = [tuple(row) for row in df.itertuples(index=False, name=None)]

conn = get_connection()
cur = conn.cursor()

cur.executemany(
    """
    INSERT INTO public.raw_patient (
        first_name, last_name, birth_date, gender, address, city, state,
        zip_code, phone_number, email, emergency_contact_name,
        emergency_contact_phone, blood_type, insurance_provider,
        insurance_number, marital_status, preferred_language,
        nationality, allergies, last_visit_date
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """,
    records
)

conn.commit()
cur.close()
conn.close()
print("Loaded", len(records), "rows into raw_patient")